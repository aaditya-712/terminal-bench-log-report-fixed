# Access Log Report Task

You are given an Apache-style access log file located at:

/app/access.log

Analyze the log file and create a JSON summary report at:

/app/out.json

The output file must contain a single JSON object with the following fields:

total_requests

The total number of requests present in /app/access.log.

unique_ips

The number of unique client IP addresses that appear in the log.

top_path

The URL path that appears most frequently in the requests.

Success Criteria

1. /app/out.json must exist and contain valid JSON.

2. The JSON object must contain these fields:
   total_requests
   unique_ips
   top_path

3. total_requests must equal the total number of requests in /app/access.log.

4. unique_ips must equal the number of unique client IP addresses in /app/access.log.

5. top_path must equal the URL path with the highest request frequency in /app/access.log.

The solution must work without internet access or external resources.