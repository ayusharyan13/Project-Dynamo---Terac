An Apache-style access log is available at `/app/access.log`. Parse the log and produce a JSON summary report at `/app/report.json`.

1. **Count total requests** — the report must contain a key `total_requests` whose integer value is the total number of request lines in the log.
2. **Count unique client IPs** — the report must contain a key `unique_ips` whose integer value is the number of distinct client IP addresses that appear in the log.
3. **Find the top path** — the report must contain a key `top_path` whose string value is the most frequently requested URL path.
4. **Save the report** — the report must be saved as a JSON file at `/app/report.json`. The file must be valid JSON containing the three keys above.

For example, given 6 requests from 3 unique IPs with `/index.html` as the most popular path, the report looks like: `{"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}`
