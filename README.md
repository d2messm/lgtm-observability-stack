# 🔭 LGTM Observability Stack

A production-ready, fully open-source observability stack using **Grafana's LGTM suite** — replacing the need for expensive SaaS tools like Datadog or New Relic.

![Stack](https://img.shields.io/badge/Grafana-11.0-orange?logo=grafana)
![Loki](https://img.shields.io/badge/Loki-3.0-yellow?logo=grafana)
![Tempo](https://img.shields.io/badge/Tempo-2.4-blue?logo=grafana)
![Mimir](https://img.shields.io/badge/Mimir-2.12-green?logo=grafana)
![Alloy](https://img.shields.io/badge/Alloy-1.1-purple?logo=grafana)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

---

## 📦 Stack Overview

| Component | Role | Port |
|-----------|------|------|
| **Loki** | Log aggregation | `3100` |
| **Grafana** | Visualization UI | `3000` |
| **Tempo** | Distributed tracing | `3200` |
| **Mimir** | Long-term metrics storage | `9009` |
| **Alloy** | Unified telemetry collector | `12345` |

```
Your Application
      │
      ▼
 Grafana Alloy  ──── Logs ────► Loki
      │          ──── Metrics ─► Mimir
      │          ──── Traces ──► Tempo
                                  │
                          Grafana UI (queries all three)
```

---

## 🚀 Quick Start

### Prerequisites

- Docker & Docker Compose
- 4GB RAM minimum (8GB recommended)

### Run the stack

```bash
git clone https://github.com/YOUR_USERNAME/lgtm-observability-stack.git
cd lgtm-observability-stack
docker-compose up -d
```

Open **http://localhost:3000** — login with `admin / admin`.

---

## 📁 Repository Structure

```
lgtm-observability-stack/
├── docker-compose.yml
├── config/
│   ├── loki/
│   │   └── loki-config.yaml        # Log aggregation config
│   ├── tempo/
│   │   └── tempo-config.yaml       # Distributed tracing config
│   ├── mimir/
│   │   └── mimir-config.yaml       # Metrics storage config
│   ├── alloy/
│   │   └── config.alloy            # Unified collector config
│   └── grafana/
│       └── provisioning/
│           ├── datasources/        # Auto-provisioned data sources
│           └── dashboards/         # Auto-provisioned dashboards
└── examples/
    ├── nodejs/                     # Node.js instrumentation example
    └── python/                     # Python/FastAPI instrumentation example
```

---

## 🔌 Instrumenting Your Application

### Send traces via OTLP

| Protocol | Alloy Endpoint |
|----------|---------------|
| gRPC     | `localhost:4319` |
| HTTP     | `localhost:4320` |

### Node.js

```bash
cd examples/nodejs
npm install
node app.js
```

### Python

```bash
cd examples/python
pip install -r requirements.txt
python app.py
```

---

## 🔍 What You Can Do in Grafana

| Feature | How |
|--------|-----|
| Query logs | Explore → Loki → `{container="your-app"}` |
| Filter errors | `{container="your-app"} \|= "error"` |
| View traces | Explore → Tempo → Search by service |
| Jump from trace → logs | Click "Logs" button on any trace span |
| Query metrics | Explore → Mimir → PromQL |

---

## ⚙️ Configuration Details

### Loki
- Schema v13 with TSDB indexing (latest recommended)
- Label-based indexing — no full-text indexing, keeps storage costs low
- Filesystem storage (swap to S3/GCS for production)

### Tempo
- Accepts OTLP over gRPC and HTTP
- `metrics_generator` derives RED metrics from traces → pushes to Mimir automatically
- Enables service graphs and span metrics without extra instrumentation

### Mimir
- Single-binary mode (horizontally scalable in microservices mode)
- Prometheus-compatible remote write endpoint
- Columnar compression for cost-effective long-term retention

### Alloy
- Auto-discovers Docker containers for log collection
- Scrapes Prometheus metrics from containers
- Acts as OTLP receiver for traces from your apps

---

## 🏭 Production Checklist

- [ ] Replace filesystem storage with **S3 or GCS** in Loki, Tempo, and Mimir
- [ ] Enable `auth_enabled: true` in Loki
- [ ] Add a reverse proxy (Nginx/Traefik) with authentication in front of Grafana
- [ ] Set explicit **retention policies** in Loki and Mimir
- [ ] Allocate at least **1GB RAM per component**
- [ ] Consider **microservices mode** for Mimir/Loki when scaling beyond single node
- [ ] Set up **alerting** via Grafana Alerting or Prometheus Alertmanager

---

## 📖 Related Article

Read the full setup walkthrough on Medium: [How to Set Up a Full Observability Stack with Grafana (LGTM + Alloy)](#)

---

## 📄 License

MIT — use freely, contributions welcome.
