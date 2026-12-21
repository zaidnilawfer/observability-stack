# Runbook: ContainerOomKilled / ContainerHighMemory

**Severity:** warning
**Meaning:** A container hit its memory limit and the kernel killed a process (OOM), or it's running above 90% of its limit and is likely to be killed.

## Triage
1. Confirm the limit and current usage:
   `docker stats --no-stream <name>` / `kubectl top pod <pod>`
2. Check whether usage grows steadily (a leak) or spikes with load. Graph
   `container_memory_working_set_bytes{name="<name>"}` over 24 hours in Grafana.
3. **JVM apps (the Ticketing API):** make sure the heap fits inside the container limit. Use
   `-XX:MaxRAMPercentage=75` rather than a fixed `-Xmx` that's bigger than the limit.

## Resolution
- **Steady growth:** find the leak (heap dump or profiler), and restart as a short-term fix.
- **Legitimate load:** raise the memory limit, or scale out horizontally.
- Set requests and limits on purpose. A container with no limit can OOM the whole host instead.
