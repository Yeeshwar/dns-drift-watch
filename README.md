# DNS Drift Watch

A passive DNS-log checker that compares observed domain-to-IP mappings with an approved baseline. It flags new mappings and rapid changes without querying DNS or connecting to external systems.

```bash
python3 dns_drift_watch.py baseline.csv observed.csv
```

Both files use `domain,ip` columns.
