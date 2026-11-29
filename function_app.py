"""Azure Functions entry point: IoT Hub (Event Hub-compatible endpoint) -> SensorGuard."""

import logging
from functools import lru_cache

import azure.functions as func

from sensorguard.cloud.runtime import build_store
from sensorguard.config import Settings
from sensorguard.pipeline import IngestPipeline
from sensorguard.service import DetectionService

app = func.FunctionApp()


@lru_cache(maxsize=1)
def get_pipeline() -> IngestPipeline:
    """One pipeline per worker process so detector baselines persist between invocations."""
    return IngestPipeline(DetectionService(Settings.from_env()), build_store())


@app.function_name("ingest_telemetry")
@app.event_hub_message_trigger(
    arg_name="events",
    event_hub_name="%IOTHUB_EVENTHUB_NAME%",
    connection="IOTHUB_EVENTHUB_CONNECTION",
    cardinality="many",
)
async def ingest_telemetry(events: list[func.EventHubEvent]) -> None:
    batch = [
        (e.get_body(), (getattr(e, "iothub_metadata", None) or {}).get("connection-device-id"))
        for e in events
    ]
    report = await get_pipeline().handle(batch)
    logging.info(
        "events=%d readings=%d anomalies=%d rejected=%d stored=%s",
        report.events,
        report.readings,
        report.anomalies,
        report.rejected,
        report.stored,
    )
