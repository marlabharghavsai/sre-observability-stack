# Observability Stack Incident Post-Mortem

## Summary
A simulated incident occurred where the `order-service` started throwing 500 Internal Server Errors for approximately 20% of requests. This resulted in an alert being fired by Prometheus and routed to Slack by Alertmanager. The issue was quickly identified as a random exception in the main request handler of the `order-service` simulating a failure to connect to a downstream payment service.

## Timeline
- **T+0m:** Load generation started on the `order-service`.
- **T+1m:** The error rate increased to ~20%, causing Prometheus metrics to spike.
- **T+3m:** The `HighErrorRate` alert was triggered by Prometheus (error rate > 5% for 2m) and fired to Alertmanager.
- **T+3m10s:** Alertmanager routed the alert to the Slack channel.
- **T+4m:** SRE investigated the incident via the Grafana "Service Health" dashboard and saw the error rate at ~20%.
- **T+5m:** SRE switched to the "Infrastructure" dashboard and observed Loki logs showing `Failed to connect to downstream payment service`.
- **T+6m:** The issue was identified in `app.py`. The simulated random failure logic was disabled.
- **T+8m:** The service was rebuilt and restarted using `docker-compose build` and `docker-compose up -d`.
- **T+10m:** Error rates dropped to 0% and the alert was marked as RESOLVED in Slack.

## Root Cause Analysis
The root cause was a deliberate simulated bug introduced into the `create_order` function of the `order-service`. The application used a random number generator and for 20% of requests, logged an error (`Failed to connect to downstream payment service`) and returned an HTTP 500 status code. This represents a typical issue like a flaky downstream dependency.

## Resolution
To resolve the incident, the code block responsible for the artificial 20% failure rate was commented out or removed in `app.py`. The `order-service` Docker image was rebuilt and the containers were restarted to apply the changes, restoring normal functionality.

## Action Items
1. Remove or comment out the simulated incident code from the `order-service`.
2. Introduce a more robust circuit breaker pattern to gracefully handle failing downstream services in a real-world scenario.
3. Add integration tests for the downstream payment service to catch similar regressions before they are deployed to production.
