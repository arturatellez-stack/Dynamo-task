There is an Apache-style access log in your working directory at `/app/access.log`.
Analyze the traffic and write a small JSON summary report so it can be reviewed.

Each log line has the form:

```
<client_ip> - - [<timestamp>] "<METHOD> <path> HTTP/<ver>" <status> <bytes>
```

Write your summary to a JSON file at `/app/report.json`.

## Success Criteria

1. A JSON file named `report.json` exists in the `/app` directory.
2. The top-level JSON value is an object whose keys are exactly `total_requests`,
   `unique_ips`, and `top_path` (no more, no fewer).
3. The values accurately reflect `/app/access.log`:
   - `total_requests` (integer): the total number of request lines in the log.
   - `unique_ips` (integer): the number of distinct client IP addresses (the first
     field of each line).
   - `top_path` (string): the request path that appears most frequently.
