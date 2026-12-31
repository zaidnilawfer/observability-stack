# Runbook: HostLowMemory

**Severity:** warning
**Meaning:** Less than 10% of memory has been available (`MemAvailable`) for
5 minutes. The kernel will soon start OOM-killing processes.

## Triage
1. Check the overall picture: `free -h`. Look at **available**, not **free**,
   because page cache is reclaimable and doesn't count as used.
2. Find the biggest processes:
   `ps -eo pid,user,rss,comm --sort=-rss | head`
3. Check whether the kernel has already killed something:
   `dmesg -T | grep -i -E 'killed process|out of memory'`
4. Check swap. Heavy swapping (`vmstat 1`, columns `si`/`so`) means the host is
   already thrashing, so expect high latency.

## Common causes
- A memory leak. Usage climbs steadily over hours or days; graph it over 7 days
  in Grafana.
- A JVM heap bigger than the host or container allows. Size it with
  `-XX:MaxRAMPercentage` instead of a fixed `-Xmx`.
- Too many containers on one host without memory limits

## Resolution
- Restart the leaking process as a short-term fix, and take a heap dump first if
  you can.
- Set memory requests and limits on every container.
- Move to an instance type with more memory, or spread the workloads out.
