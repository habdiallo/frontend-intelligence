"""One fixed palette must never be treated as an incomplete multi-theme contract."""
import copy
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fi import assess
from theme import observed_colors, validate_theme_map
from token_audit import story_matrix
from tokens import compile_contract
from visual import strict_json
from workflow import check_plan, draft_report, make_plan

FIX = Path(__file__).resolve().parents[1] / 'fixtures' / 'tokens'


def single(mode):
    contract = strict_json(FIX / 'contract.json')
    contract['theme_policy'] = mode + '-only'
    contract['themes'] = {mode: contract['themes'][mode]}
    return contract


class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.spec = strict_json(FIX / 'runtime-spec.example.json')
        self.mapping = strict_json(FIX / 'theme-map.example.json')
        self.index = strict_json(FIX / 'storybook-index.example.json')
        self.stories = strict_json(FIX / 'storybook-contract.json')

    def test_fixed_css_never_switches(self):
        for mode in ('light', 'dark'):
            compiled = compile_contract(single(mode))
            self.assertEqual(compiled['verdict'], 'PASS')
            self.assertEqual(set(compiled['resolved']), {mode})
            self.assertEqual({pair['mode'] for pair in compiled['checks']}, {mode})
            self.assertIn('color-scheme: ' + mode, compiled['css'])
            self.assertNotIn('prefers-color-scheme', compiled['css'])
            self.assertNotIn('data-theme', compiled['css'])

    def test_explicit_multi_retains_existing_css(self):
        contract = strict_json(FIX / 'contract.json')
        original = compile_contract(contract)
        contract['theme_policy'] = 'multi-theme'
        self.assertEqual(compile_contract(contract)['css'], original['css'])
        del contract['themes']['dark']
        with self.assertRaises(ValueError):
            compile_contract(contract)

    def test_reject_implicit_downgrade_and_mismatches(self):
        for policy in (None, '', 'system', 'dark-only', 'multi-theme', []):
            contract = single('light')
            contract['theme_policy'] = policy
            with self.assertRaises(ValueError):
                compile_contract(contract)
        contract = strict_json(FIX / 'contract.json')
        contract['theme_policy'] = 'light-only'
        with self.assertRaises(ValueError):
            compile_contract(contract)

    def test_keep_all_contrast_and_role_checks(self):
        for mode in ('light', 'dark'):
            contract = single(mode)
            theme = contract['themes'][mode]
            theme['semantic.color.text'] = theme['semantic.color.surface']
            self.assertEqual(compile_contract(contract)['verdict'], 'FAIL')
            del theme['semantic.color.text']
            with self.assertRaises(ValueError):
                compile_contract(contract)

    def test_matching_single_contexts_and_story_route(self):
        for mode in ('light', 'dark'):
            spec = copy.deepcopy(self.spec)
            contract = single(mode)
            compiled = compile_contract(contract)
            self.mapping['token_contract_id'] = compiled['contract_id']
            self.stories['theme_policy'] = contract['theme_policy']
            for case in spec['cases']:
                case['contexts'] = [key for key in case['contexts'] if key.endswith(mode)]
            validate_theme_map(contract, compiled, spec, self.mapping)
            self.assertEqual(story_matrix(self.index, self.stories, spec)['verdict'], 'MATRIX_PASS')
            self.stories['theme_policy'] = 'multi-theme'
            self.assertEqual(story_matrix(self.index, self.stories, spec)['verdict'], 'FAIL')

    def test_reject_compiled_palette_from_another_contract(self):
        compiled = compile_contract(single('light'))
        self.mapping['token_contract_id'] = compiled['contract_id']
        with self.assertRaisesRegex(ValueError, 'contract mismatch'):
            validate_theme_map(single('dark'), compiled, self.spec, self.mapping)

    def test_policy_lookup_ignores_relative_config_and_sibling_roots(self):
        from theme_policy import project_policy
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {'XDG_CONFIG_HOME': 'relative'}):
            config = Path(tmp, '.config', 'frontend-intelligence', 'theme-policies.json')
            config.parent.mkdir(parents=True)
            root = Path(tmp, 'project').resolve()
            config.write_text(json.dumps({str(root): 'dark-only'}))
            with patch.object(Path, 'home', return_value=Path(tmp)):
                self.assertEqual(project_policy(root), 'dark-only')
                self.assertEqual(project_policy(root / 'child'), 'multi-theme')
                self.assertEqual(project_policy(root.with_name('sibling')), 'multi-theme')

    def test_mixed_viewports_do_not_satisfy_multi(self):
        for case in self.spec['cases']:
            case['contexts'] = ['mobile-light', 'desktop-dark']
        self.assertEqual(story_matrix(self.index, self.stories, self.spec)['verdict'], 'FAIL')

    def test_opposite_os_preference_does_not_change_product_palette(self):
        for mode in ('light', 'dark'):
            contract = single(mode)
            compiled = compile_contract(contract)
            self.mapping['token_contract_id'] = compiled['contract_id']
            validate_theme_map(contract, compiled, self.spec, self.mapping)
            planned = observed_colors(compiled, self.spec, self.mapping, {})
            self.assertEqual({r['theme'] for r in planned}, {mode})
            self.assertEqual({r['preference'] for r in planned}, {'light', 'dark'})
            self.assertEqual({r['status'] for r in planned}, {'UNVERIFIED'})
            rows = {}
            for r in planned:
                row = rows.setdefault((r['case'], r['context']), {'status': 'PASS', 'probes': {}})
                row['probes'].setdefault(r['probe'], {})[r['property']] = r['expected']
            checks = observed_colors(compiled, self.spec, self.mapping, rows)
            self.assertEqual({r['status'] for r in checks}, {'PASS'})
            opposite = next(r for r in planned if r['preference'] != mode)
            row = rows[opposite['case'], opposite['context']]
            row['probes'][opposite['probe']][opposite['property']] = 'transparent'
            self.assertIn('FAIL', {r['status'] for r in observed_colors(compiled, self.spec, self.mapping, rows)})

    def test_bind_project_policy_to_plan_and_reject_contract_drift(self):
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {'XDG_CONFIG_HOME': tmp}):
            root = Path(tmp, 'project')
            root.mkdir()
            config = Path(tmp, 'frontend-intelligence', 'theme-policies.json')
            config.parent.mkdir()
            config.write_text(json.dumps({str(root.resolve()): 'light-only'}))
            args = (root, 'audit', 'web', 'M', 'existing', ['tokens', 'theme'])
            plan = make_plan(*args)
            self.assertEqual(plan['theme_policy'], 'light-only')
            with self.assertRaises(ValueError):
                make_plan(*args, theme_policy='dark-only')
            report = draft_report(root, plan, 'test')
            with self.assertRaisesRegex(ValueError, 'policy mismatch'):
                assess(root, plan, report, tmp, token_contract=single('dark'))
            config.unlink()
            self.assertEqual(make_plan(*args)['theme_policy'], 'multi-theme')
            self.assertNotEqual(make_plan(*args)['id'], plan['id'])
            self.assertEqual(check_plan(root, plan), plan['snapshot'])
