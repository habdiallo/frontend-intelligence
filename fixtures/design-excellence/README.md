# Design Excellence demo — synthetic brief, no UI quality claim

The existing V4 demo project is a safe small fixture. The example audit plan and report in `validation/v4.1/` were generated against `fixtures/demo`. They intentionally have no render, interaction or user evidence. Expected verdict: UNVERIFIED, exit 1. This demonstrates that missing evidence is not treated as success. The separate illustrative design brief uses a synthetic invoicing workflow; it is not the actual demo project's brief and has no user research claim. Run from the package root:

```sh
mkdir -p /tmp/fi41-evidence
python engine/v41.py plan fixtures/demo --mode audit --platform web --risk M --design-scope flow visual storybook > /tmp/fi41-plan.json
python engine/v41.py draft fixtures/demo /tmp/fi41-plan.json --builder demo-agent > /tmp/fi41-report.json
python engine/v41.py validate fixtures/demo /tmp/fi41-plan.json /tmp/fi41-report.json --evidence-root /tmp/fi41-evidence
```

For a real app replace the scope/tags and inspect actual UI. Use the template instead of inventing claims. Unit tests use tiny synthetic PNGs and logs to exercise the contract, not to measure visual or UX quality.
