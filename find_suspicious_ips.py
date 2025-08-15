import re
from collections import Counter

# Step 1: Read the log file
with open("log.txt", "r") as file:
    log_data = file.read()

# Step 2: Extract IP addresses using regex
# Explanation: \d+ = numbers, \. = dot, {1,3} means 1-3 digits per octet
ip_pattern = r"(\d+\.\d+\.\d+\.\d+)"
ip_addresses = re.findall(ip_pattern, log_data)

# Step 3: Count how many times each IP appears
ip_counts = Counter(ip_addresses)

# Step 4: Print only IPs that appear more than once
print("Suspicious IPs (appear more than once):")
for ip, count in ip_counts.items():
    if count > 1:
        print(f"{ip} - {count} times")
