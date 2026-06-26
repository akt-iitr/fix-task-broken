There is an Apache-style access log at /app/access.log. Parse it and write a JSON summary to /app/report.json.

The JSON object must contain exactly these three keys:

- `total_requests` — integer count of all log lines
- `unique_ips` — integer count of distinct client IP addresses
- `top_path` — string, the URL path that appears most often across all requests

Success criteria:

1. /app/report.json exists and is valid JSON.
2. `total_requests` is the correct integer count of requests in the log.
3. `unique_ips` is the correct integer count of unique client IPs.
4. `top_path` is the path string with the highest request count.
