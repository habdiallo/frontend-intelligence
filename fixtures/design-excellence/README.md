# Design Excellence demo — synthetic brief, no UI quality claim

The demo project at `fixtures/demo` is a small synthetic fixture. Generate a fresh audit plan and report using the commands below. The draft intentionally has no render, interaction or user evidence. Expected verdict: UNVERIFIED, exit 1. This demonstrates that missing evidence is not treated as success. The separate illustrative design brief uses a synthetic invoicing workflow; it is not the actual demo project's brief and has no user research claim. Run from the package root:

```sh
mkdir -p /tmp/fi-evidence
python engine/fi.py plan fixtures/demo --mode audit --platform web --risk M --design-scope flow visual storybook > /tmp/fi-plan.json
python engine/fi.py draft fixtures/demo /tmp/fi-plan.json --builder demo-agent > /tmp/fi-report.json
python engine/fi.py validate fixtures/demo /tmp/fi-plan.json /tmp/fi-report.json --evidence-root /tmp/fi-evidence
```

For a real app replace the scope/tags and inspect actual UI. Use the template instead of inventing claims. Unit tests use tiny synthetic PNGs and logs to exercise the contract, not to measure visual or UX quality.
