# SensorGuard Copilot

[![CI](https://github.com/OWNER/sensorguard-copilot/actions/workflows/ci.yml/badge.svg)](https://github.com/OWNER/sensorguard-copilot/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Azure](https://img.shields.io/badge/Azure-IoT%20Hub%20%7C%20Functions%20%7C%20OpenAI-0078D4)
![License](https://img.shields.io/badge/license-MIT-green)

Edge-to-cloud monitoring for small factories, workshops and buildings. Low-cost ESP32 sensors
stream to **Azure IoT Hub**, an **Azure Function** detects anomalies with online ML detectors, and
operators ask questions in plain language ("Why did the compressor overheat?") answered by an
**Azure OpenAI** copilot grounded in recorded anomalies and equipment manuals.

## Features

- ESP32 firmware (C++/Arduino) publishing over verified TLS with SAS authentication
- Rolling z-score and EWMA detectors with baseline-poisoning protection
- Event-driven Azure Function (Python), anomalies persisted to Cosmos DB with Entra ID auth
- Grounded copilot: Azure AI Search retrieval, Azure OpenAI answers, prompt-injection mitigations
- FastAPI service for direct ingestion, anomaly queries and the copilot endpoint
- Infrastructure as code (Bicep), CI on Python 3.11 to 3.13, Docker image running as non-root
- 68 tests, 97% coverage on the core (thin Azure SDK wrappers are excluded and smoke-tested)

## Quick start (local, no Azure needed)

```bash
git clone https://github.com/OWNER/sensorguard-copilot && cd sensorguard-copilot
pip install -e ".[dev]"
pytest
SENSORGUARD_API_KEY=changeme python -m sensorguard.api
```

```bash
curl -X POST localhost:8000/v1/readings -H "X-API-Key: changeme" \
  -H "Content-Type: application/json" \
  -d '{"device_id":"esp32-01","metric":"temp","value":23.4}'
```

Azure deployment and the end-to-end smoke test are in [docs/deployment.md](docs/deployment.md).
Design decisions and known limits are in [docs/architecture.md](docs/architecture.md).

## API

| Method | Path | Purpose |
|---|---|---|
| POST | `/v1/readings` | Score one reading |
| POST | `/v1/readings/batch` | Score up to 500 readings |
| GET | `/v1/anomalies?limit=50&device_id=` | Recent anomalies |
| POST | `/v1/copilot/ask` | Ask the copilot (503 until Azure OpenAI is configured) |
| GET | `/healthz` | Liveness and stream count |

## Configuration

| Variable | Default | Meaning |
|---|---|---|
| `SENSORGUARD_API_KEY` | unset | Enables API-key auth. Always set it outside local dev. |
| `SENSORGUARD_DETECTOR` | `zscore` | `zscore` or `ewma` |
| `SENSORGUARD_WINDOW` / `ALPHA` | 60 / 0.1 | z-score window; EWMA smoothing |
| `SENSORGUARD_THRESHOLD` | 3.0 | Score above which a reading is anomalous |
| `SENSORGUARD_MIN_SAMPLES` | 10 | Warm-up size and level-shift acceptance length |
| `COSMOS_ENDPOINT` | unset | Enables anomaly persistence |
| `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT` | unset | Enables the copilot |
| `SEARCH_ENDPOINT`, `SEARCH_INDEX` | unset, `manuals` | Azure AI Search; otherwise local `MANUALS_DIR` |

## Layout

```
function_app.py        Azure Functions entry point (IoT Hub trigger)
src/sensorguard/       detectors, service, ingest, pipeline, api, copilot/, cloud/
infra/main.bicep       IoT Hub, Function App, Cosmos DB, OpenAI, AI Search, monitoring, RBAC
firmware/              ESP32 publisher sketch
scripts/               SAS token generator, manuals indexer
data/manuals/          sample (illustrative) manual for the copilot
docs/                  architecture and deployment
```

## Roadmap

- Dashboard web UI and Container Apps hosting for the API
- Device Provisioning Service and X.509 instead of hand-made SAS tokens
- Persisted detector state and raw-telemetry storage
- Prometheus-style metrics and alert rules (email / Teams webhooks)
- Evaluation set for copilot answer quality

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Released under the [MIT License](LICENSE).
