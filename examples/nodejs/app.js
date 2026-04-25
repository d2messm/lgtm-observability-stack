// Grafana LGTM Stack — Node.js Instrumentation Example
// Sends traces to Alloy via OTLP HTTP

const { NodeSDK } = require('@opentelemetry/sdk-node');
const { OTLPTraceExporter } = require('@opentelemetry/exporter-trace-otlp-http');
const { getNodeAutoInstrumentations } = require('@opentelemetry/auto-instrumentations-node');
const { Resource } = require('@opentelemetry/resources');
const { SemanticResourceAttributes } = require('@opentelemetry/semantic-conventions');

// Initialize OpenTelemetry SDK
const sdk = new NodeSDK({
  resource: new Resource({
    [SemanticResourceAttributes.SERVICE_NAME]: 'my-node-app',
    [SemanticResourceAttributes.SERVICE_VERSION]: '1.0.0',
    environment: 'development',
  }),
  traceExporter: new OTLPTraceExporter({
    // Alloy's OTLP HTTP port (mapped to host)
    url: 'http://localhost:4320/v1/traces',
  }),
  instrumentations: [
    getNodeAutoInstrumentations({
      '@opentelemetry/instrumentation-http': { enabled: true },
      '@opentelemetry/instrumentation-express': { enabled: true },
    }),
  ],
});

sdk.start();

// Graceful shutdown
process.on('SIGTERM', () => {
  sdk.shutdown().then(() => process.exit(0));
});

// ─── Sample Express App ───────────────────────────────────────────────────────

const express = require('express');
const app = express();

app.get('/', (req, res) => {
  res.json({ message: 'Hello from instrumented Node.js app!' });
});

app.get('/slow', async (req, res) => {
  // Simulate a slow endpoint — useful for testing trace latency
  await new Promise(resolve => setTimeout(resolve, Math.random() * 1000));
  res.json({ message: 'Slow response' });
});

app.get('/error', (req, res) => {
  // Simulate an error — appears as a failed span in Tempo
  throw new Error('Intentional test error');
});

app.use((err, req, res, next) => {
  console.error(err.message);
  res.status(500).json({ error: err.message });
});

app.listen(8080, () => {
  console.log('App running on http://localhost:8080');
  console.log('Traces → Alloy → Tempo');
});
