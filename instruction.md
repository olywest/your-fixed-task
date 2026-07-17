There is an Apache-style access log at /app/access.log. Analyze the traffic and
write a summary report to /app/report.json.

The report must be a JSON object containing exactly these three keys:

- total_requests: integer, the total number of log lines (non-blank).
- unique_ips: integer, the count of distinct client IP addresses.
- top_path: string, the request path with the most requests. If there is a tie,
  use the path that comes first alphabetically.

Do not modify /app/access.log. Do not include any keys other than the three
listed above.

You have 120 seconds to complete this task.
