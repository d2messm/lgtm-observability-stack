# Grafana LGTM Stack — Python/FastAPI Instrumentation Example
# Sends traces to Alloy via OTLP HTTP

from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.instrumentation.httpx import HTTPXClientInstrumentor

import asyncio
import random
import uvicorn
from fastapi import FastAPI, HTTPException

# ── OpenTelemetry Setup ───────────────────────────────────────────────────────

resource = Resource.create({
    "service.name": "my-python-app",
    "service.version": "1.0.0",
    "deployment.environment": "development",
})

provider = TracerProvider(resource=resource)

exporter = OTLPSpanExporter(
    # Alloy's OTLP HTTP port (mapped to host)
    endpoint="http://localhost:4320/v1/traces"
)

provider.add_span_processor(BatchSpanProcessor(exporter))
trace.set_tracer_provider(provider)

tracer = trace.get_tracer(__name__)

# ── FastAPI App ───────────────────────────────────────────────────────────────

app = FastAPI(title="LGTM Python Example")

# Auto-instrument FastAPI and HTTPX
FastAPIInstrumentor.instrument_app(app)
HTTPXClientInstrumentor().instrument()


@app.get("/")
async def root():
    return {"message": "Hello from instrumented Python app!"}


@app.get("/slow")
async def slow_endpoint():
    """Simulate a slow endpoint — useful for testing trace latency in Tempo."""
    delay = random.uniform(0.1, 1.5)
    await asyncio.sleep(delay)
    return {"message": "Slow response", "delay_seconds": round(delay, 3)}


@app.get("/error")
async def error_endpoint():
    """Simulate an error — appears as a failed span in Tempo."""
    raise HTTPException(status_code=500, detail="Intentional test error")


@app.get("/custom-span")
async def custom_span():
    """Example of adding a custom span with attributes."""
    with tracer.start_as_current_span("custom-operation") as span:
        span.set_attribute("custom.attribute", "example-value")
        span.set_attribute("user.id", "user-123")

        await asyncio.sleep(0.05)
        result = {"computed": True}

        span.add_event("computation-complete")
        return result


if __name__ == "__main__":
    print("App running on http://localhost:8080")
    print("Traces → Alloy → Tempo")
    uvicorn.run(app, host="0.0.0.0", port=8080)
