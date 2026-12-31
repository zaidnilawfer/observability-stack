# Runbook: EndpointSlow

**Severity:** warning
**Meaning:** The blackbox exporter's average probe time for an endpoint has
been above 2 seconds for 5 minutes. Users are probably seeing slow pages.

## Triage
1. Break down where the time goes:
   `curl "http://localhost:9115/probe?module=http_2xx&target=<url>&debug=true"`.
   The `probe_http_duration_seconds` phases show **resolve** (DNS),
   **connect** (TCP), **tls**, **processing** (server time to first byte) and
   **transfer**.
2. Read the phases:
   - **resolve** slow: a DNS problem
   - **connect** or **tls** slow: a network issue or an overloaded load balancer
   - **processing** slow: the application or its database is the bottleneck
3. If it's processing: check the app's CPU and memory alerts, the database's
   slow query log, and any downstream API it calls.

## Resolution
- **App or database:** scale out, fix the slow query (missing index?), or add
  caching.
- **Network or load balancer:** check the provider's status page and the ALB metrics.
- If it started with a deploy, roll back.
