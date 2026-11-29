# Changelog

## [0.2.0] - 2026-11-29

### Added
- Azure IoT Hub ingestion through an Event Hub-triggered Azure Function.
- Cosmos DB anomaly persistence with Entra ID authentication and 30-day TTL.
- Grounded copilot (`/v1/copilot/ask`) using Azure AI Search and Azure OpenAI.
- Bicep infrastructure, manual deploy workflow, SAS token and manuals indexing scripts.
- Device identity override, payload parsing limits, stopword-aware retrieval.

### Changed
- ESP32 firmware now publishes to IoT Hub instead of directly to the API.
- Anomaly listing supports a `device_id` filter.

## [0.1.0] - 2026-11-29

### Added
- Rolling z-score and EWMA streaming detectors, FastAPI ingestion service, Docker, CI.
