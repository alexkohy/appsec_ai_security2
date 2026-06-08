# AppSec AI Security Labs

Scenario-driven AI security lab platform for AppSec teams and developers.

Repository: `https://github.com/alexkohy/appsec_ai_security2`

The app is focused on reproducing real AI security failure modes locally:

- Prompt injection
- System prompt leakage
- RAG cross-tenant exposure
- Sensitive data in AI logs
- Agent tool abuse
- MCP tool overexposure
- Model gateway bypass
- Unsafe output handling

It is built as a local learning and review workspace:

- Run a lab scenario with a deterministic simulator
- Inspect the architecture in the AI workspace
- Persist outcomes and findings to a local report register
- Use the generated evidence and remediation notes in developer reviews

## Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m app.main
```

Open `http://127.0.0.1:5000/`

## Core Model

The app now uses a simpler domain model:

- `lab`: the AI security scenario
- `probes`: the abuse indicators used in the scenario
- `execution`: a single simulator run with payload and outcome
- `finding`: evidence, severity, and remediation from that run

Run history is stored in `reports/lab_runs.json`.

## Notes

- Audit logging is enabled by default, but raw audit logging is off by default.
- The simulator is deterministic and intentionally explainable. It is designed for training, review, and workflow rehearsal rather than realistic exploit automation.
