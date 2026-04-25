#!/bin/bash
# ─────────────────────────────────────────────────────────────────────────────
# LGTM Stack — Quick Setup Script
# ─────────────────────────────────────────────────────────────────────────────

set -e

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}🔭 Starting LGTM Observability Stack...${NC}"
echo ""

# Check prerequisites
if ! command -v docker &> /dev/null; then
    echo "❌ Docker not found. Please install Docker first."
    exit 1
fi

if ! command -v docker-compose &> /dev/null && ! docker compose version &> /dev/null; then
    echo "❌ Docker Compose not found. Please install Docker Compose first."
    exit 1
fi

# Pull images
echo -e "${YELLOW}📦 Pulling images...${NC}"
docker-compose pull

# Start the stack
echo -e "${YELLOW}🚀 Starting services...${NC}"
docker-compose up -d

# Wait for Grafana to be ready
echo -e "${YELLOW}⏳ Waiting for Grafana to be ready...${NC}"
until curl -s http://localhost:3000/api/health | grep -q "ok"; do
    sleep 2
done

echo ""
echo -e "${GREEN}✅ Stack is up and running!${NC}"
echo ""
echo "  📊 Grafana:  http://localhost:3000  (admin / admin)"
echo "  📜 Loki:     http://localhost:3100"
echo "  🔍 Tempo:    http://localhost:3200"
echo "  📈 Mimir:    http://localhost:9009"
echo "  🔗 Alloy:    http://localhost:12345"
echo ""
echo "  OTLP gRPC:  localhost:4319"
echo "  OTLP HTTP:  localhost:4320"
echo ""
echo -e "${YELLOW}Tip: Run 'docker-compose logs -f' to follow logs${NC}"
