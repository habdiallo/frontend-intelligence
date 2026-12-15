"""Practice routing and evidence integrity. Synthetic artifacts do not represent product checks."""
import hashlib
import tempfile
import unittest
from pathlib import Path

from practices import CATALOG, GATE, ROOT, read_practices
from routing import POLICY, digest
from workflow import make_plan, check_plan, draft_report, validate_gates


class PracticeTests(unittest.TestCase):
    def test_composition_by_task_and_platform(self):
        forms = self.make(['forms'])['practices']
        self.assertIn('FOR-08', forms)
        self.assertIn('VIS-19', forms)
        self.assertNotIn('VIS-19', self.make(['forms'], 'native')['practices'])
        self.assertNotIn('FOR-08', self.make(['visual'])['practices'])
        self.assertIn('RET-11', self.make(['feedback'])['practices'])
        self.assertIn('RET-11', self.make(['shared'])['practices'])

    def test_copy_and_hierarchy_follow_ui_work_across_platforms(self):
        for mode in ('audit', 'design', 'implement'):
            for platform in ('web', 'native', 'both'):
                for tag in ('content', 'feedback', 'visual', 'shared', 'forms', 'system'):
                    with self.subTest(mode=mode, platform=platform, tag=tag):
                        plan = make_plan(self.project, mode, platform, 'S', 'existing', [tag])
                        for key, owner in (('TXT-04', 'experience-lead'),
                                           ('VIS-20', 'visual-design-lead')):
                            rule = plan['practices'][key]
                            self.assertEqual(rule['owner'], owner)
                            self.assertEqual(rule['level'], 'B')
                            self.assertIn(rule['skill'], plan['skills'])

    def test_copy_and_hierarchy_require_individual_evidence(self):
        for key in ('TXT-04', 'VIS-20'):
            with self.subTest(key=key):
                row = self.rows[key]
                row['paths'] = []
                self.verify('INVALID')
                row['paths'] = ['observations']
                self.verify('STRUCTURAL_PASS')

    def test_missing_layout_decision_is_detected(self):
        for key in ('VIS-19', 'FOR-08', 'TXT-04', 'VIS-20'):
            with self.subTest(key=key):
                row = self.rows.pop(key)
                self.verify('INVALID')
                self.rows[key] = row

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.project = self.root / 'project'
        self.project.mkdir()
        (self.root / 'observations').write_bytes(b'unit test only')
        self.evidence = {'path': 'observations', 'method': 'fixture',
                         'sha256': hashlib.sha256(b'unit test only').hexdigest()}
        self.plan = self.make(['selection', 'forms'])
        self.report = draft_report(self.project, self.plan, 'unit')
        for gate in self.report['gates']:
            gate.update(status='PASS', evidence=[self.evidence])
        self.gate = next(g for g in self.report['gates'] if g['id'] == GATE)
        self.rows = self.gate['decisions']
        for decision in self.rows.values():
            decision.update(status='PASS', reason='synthetic unit test', paths=['observations'])

    def make(self, tags, platform='web'):
        return make_plan(self.project, 'audit', platform, 'S', 'existing', tags)

    def verify(self, expected):
        self.assertEqual(validate_gates(self.project, self.plan, self.report, self.root)['verdict'], expected)

    def test_catalog_is_reachable(self):
        tags = list(set(POLICY['domains']) - {'native', 'web'})
        plan = self.make(tags, 'both')
        self.assertEqual(set(plan['practices']), set(CATALOG))
        for key, row in CATALOG.items():
            self.assertLessEqual(set(row['triggers']), POLICY['domains'].keys(), key)
            self.assertIn(row['skill'], plan['skills'])
            self.assertIn('ui-practices', (ROOT / 'agents' / (row['owner'] + '.md')).read_text())
            self.assertIn('ui-practices', (ROOT / 'skills' / row['skill'] / 'SKILL.md').read_text())

    def test_catalog_rejects_bad_rows(self):
        text = (ROOT / 'knowledge/ui-practices.md').read_text()
        for bad in (text + text, text.replace('TOK-01 | B', 'TOK-01 | X'),
                    text.replace('design-system-architect', 'missing-agent'),
                    text.replace(' | Choix de couleur |', ' | |')):
            with self.assertRaises(ValueError):
                read_practices(bad)

    def test_non_ui_skips_gate(self):
        self.assertNotIn(GATE, self.make(['security'])['gates'])

    def test_native_scope(self):
        plan = self.make(['selection'], 'native')
        self.assertIn('MOB-01', plan['practices'])
        self.assertNotIn('SEL-04', plan['practices'])
        self.assertNotIn('ACC-03', plan['practices'])
        self.assertIn('accessibility', plan['gates'])
        self.assertIn('SEL-01', plan['practices'])

    def test_minimal_selection(self):
        self.assertIn('SEL-04', self.rows)
        self.assertNotIn('IA-01', self.rows)
        self.assertNotIn('DAT-04', self.rows)
        self.assertNotIn('MOB-01', self.rows)
        self.assertIn('component-architecture', self.plan['skills'])

    def test_drag_web(self):
        self.assertIn('ACC-06', self.make(['drag'])['practices'])

    def test_intent(self):
        plan = self.make(['ai-ui'])
        self.assertIn('security', plan['gates'])
        self.assertIn('IA-01', plan['practices'])

    def test_catalogue(self):
        self.assertIn('QA-01', self.make(['storybook'])['practices'])

    def test_mutated_plan(self):
        del self.plan['practices']['SEL-01']
        self.plan['id'] = digest({k: v for k, v in self.plan.items() if k != 'id'})
        with self.assertRaises(ValueError):
            check_plan(self.project, self.plan)

    def test_structural_pass(self):
        self.verify('STRUCTURAL_PASS')

    def test_incomplete(self):
        del self.rows['FOR-01']
        self.verify('INVALID')

    def test_bad_path(self):
        self.rows['FOR-03']['paths'] = ['unverified']
        self.verify('INVALID')

    def test_undocumented_exception(self):
        self.rows['FOR-03'].update(status='OUT_OF_SCOPE', reason=' ')
        self.verify('INVALID')

    def test_normative_waiver(self):
        self.rows['ACC-01']['status'] = 'ADAPTED'
        self.verify('INVALID')

    def test_aesthetic_veto(self):
        self.rows['VIS-05']['status'] = 'FAIL'
        self.gate['status'] = 'FAIL'
        self.verify('INVALID')

    def test_reviewed_alternative(self):
        self.rows['FOR-03'].update(status='ADAPTED', reason='Explicit platform convention')
        self.rows['VIS-05'].update(status='OUT_OF_SCOPE', reason='No density decision')
        self.verify('STRUCTURAL_PASS')

    def test_unverified_cannot_pass(self):
        self.rows['SEL-01']['status'] = 'UNVERIFIED'
        self.verify('INVALID')
        self.gate['status'] = 'UNVERIFIED'
        self.verify('UNVERIFIED')

    def test_failed_decision_still_requires_checked_artifact(self):
        self.rows['FOR-01']['status'] = 'FAIL'
        self.gate['status'] = 'FAIL'
        self.verify('FAIL')
        (self.root / 'observations').write_bytes(b'changed')
        self.verify('INVALID')

    def test_denominators(self):
        self.rows['FOR-03'].update(status='ADAPTED', reason='Alternative verified')
        self.rows['VIS-05'].update(status='OUT_OF_SCOPE', reason='Unchanged')
        stats = validate_gates(self.project, self.plan, self.report, self.root)['practices']
        self.assertEqual(stats['planned'], len(self.rows))
        self.assertEqual(stats['in_scope'], len(self.rows) - 1)
        self.assertEqual(stats['by_status']['PASS'], len(self.rows) - 2)

    def test_in_memory_policy_isolation(self):
        self.plan['practices']['FOR-03']['level'] = 'E'
        self.assertEqual(CATALOG['FOR-03']['level'], 'C')
        self.plan['id'] = digest({k: v for k, v in self.plan.items() if k != 'id'})
        with self.assertRaises(ValueError):
            check_plan(self.project, self.plan)
