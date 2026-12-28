"""Exercise the AI-writing gate through the same CLI used by the orchestrator."""
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


CLI = Path(__file__).with_name('fi.py')


class AIWritingGateTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        base = Path(temp.name)
        self.project = base / 'project'
        self.project.mkdir()
        (self.project / 'package.json').write_text('{}', encoding='utf-8')
        self.evidence = base / 'evidence'
        self.evidence.mkdir()
        self.plan_path = base / 'plan.json'
        self.report_path = base / 'report.json'

    def cli(self, *args, exit_code=0):
        run = subprocess.run(
            [sys.executable, str(CLI), *map(str, args)],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(run.returncode, exit_code, run.stdout + run.stderr)
        return json.loads(run.stdout)

    def plan(self, *tags):
        return self.cli('plan', self.project, '--mode', 'audit',
                        '--platform', 'web', '--risk', 'S', *tags)

    def test_skill_routing(self):
        content = self.plan('content')
        self.assertIn('content-review', content['gates'])
        self.assertIn('ai-use-review', content['gates'])
        self.assertIn('ai-writing-detection', content['skills'])
        self.assertNotIn('ai-use-review', self.plan('performance')['gates'])
        self.assertEqual(self.plan('ai-use')['design']['scope'], 'none')

    def test_required_gate_blocks_unverified_or_confirmed_use(self):
        plan = self.plan('ai-use')
        self.plan_path.write_text(json.dumps(plan), encoding='utf-8')
        report = self.cli('draft', self.project, self.plan_path, '--builder', 'fixture')
        proof = self.evidence / 'source.txt'
        proof.write_text('Synthetic provenance record for CLI testing.', encoding='utf-8')
        reference = {'path': proof.name, 'sha256': hashlib.sha256(proof.read_bytes()).hexdigest(),
                     'method': 'synthetic fixture'}
        gate = next(item for item in report['gates'] if item['id'] == 'ai-use-review')
        for item in report['gates']:
            if item is not gate:
                item.update(status='PASS', evidence=[reference])

        def check(command, verdict, exit_code):
            self.report_path.write_text(json.dumps(report), encoding='utf-8')
            result = self.cli(command, self.project, self.plan_path, self.report_path,
                              '--evidence-root', self.evidence, exit_code=exit_code)
            self.assertEqual(result['verdict'], verdict)

        check('assess', 'UNVERIFIED', 1)
        gate.update(status='FAIL', reason='Fixture records generated copy', evidence=[reference])
        check('assess', 'FAIL', 1)
        gate.update(evidence=[])
        check('validate', 'INVALID', 1)
        gate.update(status='PASS', reason='Fixture records human provenance', evidence=[reference])
        check('validate', 'STRUCTURAL_PASS', 0)
        check('assess', 'CHECKS_PASS', 0)
        proof.write_text('Edited after report.', encoding='utf-8')
        check('assess', 'INVALID', 1)
