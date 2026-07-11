There is an Apache-style access log in the working directory at `/app/access.log`. Analyze the traffic and summarize the statistics.

Your submission must satisfy the following criteria:
1. Parse the log file and compute:
   - The total number of requests (`total_requests`).
   - The number of unique client IP addresses (`unique_ips`).
   - The most requested URL path (`top_path`).
2. Write the computed results to `/app/report.json` in the following JSON format:
   ```json
   {
     "total_requests": <integer>,
     "unique_ips": <integer>,
     "top_path": "<string>"
   }
   ```
