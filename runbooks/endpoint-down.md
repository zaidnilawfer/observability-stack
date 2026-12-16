# Runbook: EndpointDown

**Severity:** critical
**Meaning:** The blackbox exporter has failed to probe an endpoint for 2 minutes.

## Triage
1. Find out why the probe failed. Open the exporter's debug output for the target:
   `curl "http://localhost:9115/probe?module=http_2xx&target=<url>&debug=true"`.
   It shows DNS resolution, the connection, TLS and the HTTP status step by step.
2. Reproduce it from outside: `curl -sv <url>`
3. Classify it:
   - **DNS failure:** check the record or registrar
   - **Connection refused or timeout:** the service is down, or a firewall or security group is blocking it
   - **TLS error:** the certificate is expired, the hostname doesn't match, or the chain is incomplete
   - **Wrong status (5xx):** the app is up but unhealthy. Check its logs.

## Resolution
Fix the failing layer, then confirm `probe_success == 1` in Prometheus.
If the outage affected users, write a short incident note.
