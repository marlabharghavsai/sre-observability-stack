# SRE Observability Stack

This repository contains a full observability stack (Prometheus, Grafana, Loki, Alertmanager) deployed via Docker Compose to monitor a simulated microservice (`order-service`).

## Architecture

- **nginx:** Reverse proxy load balancing requests to three order-service replicas.
- **order-service:** A Python Flask app that exposes metrics and sends logs to Loki.
- **prometheus:** Scrapes metrics from the order-service.
- **grafana:** Visualizes metrics and logs.
- **loki:** Stores logs pushed by the order-service.
- **alertmanager:** Handles alerts triggered by Prometheus and routes them to Slack.

## Setup

1. Copy `.env.example` to `.env` and configure your `SLACK_WEBHOOK_URL`:
   ```bash
   cp .env.example .env
   # Edit .env and update SLACK_WEBHOOK_URL
   ```

2. Start the stack using Docker Compose:
   ```bash
   docker-compose up -d --build
   ```

3. Access the Grafana dashboards at `http://localhost:3000`. The default credentials are `admin` / `admin`. You can view the "Service Health" and "Infrastructure" dashboards.

## Triggering the Incident Simulation

To trigger the simulated incident (20% error rate on the order-service), simply generate load against the service:

```bash
while true; do curl -s http://localhost:80/order > /dev/null; sleep 0.1; done
```

Watch the Grafana dashboards. After 2 minutes of the error rate being above 5%, you will receive an alert in your configured Slack channel.

Check `postmortem.md` for a complete breakdown of the simulated incident and resolution.
