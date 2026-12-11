# Runbook: InstanceDown

**Severity:** critical
**Meaning:** Prometheus could not scrape a target for 2 minutes.

## Triage
1. Check whether the target is reachable from Prometheus:
   `curl -s http://<instance>/metrics | head` (from the Prometheus host or container)
2. Check the service and container status:
   `docker compose ps` / `systemctl status <service>` / `kubectl get pods`
3. Check the target's logs for crashes or OOM kills:
   `docker compose logs --tail=100 <service>` / `journalctl -u <service> -n 100`

## Common causes
- The process crashed or was OOM-killed. Check memory limits.
- Host is down or there's a network partition.
- Firewall or security group change blocking the metrics port.

## Resolution
Restart the service if it crashed, then find the root cause from the logs.
If the host is gone, fail over or replace it, then confirm `up == 1` in Prometheus.
