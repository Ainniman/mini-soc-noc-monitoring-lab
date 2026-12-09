import re
from collections import Counter

log_file = "logs/auth.log"

failed_attempts = Counter()

with open(log_file, "r") as file:
    for line in file:
        if "Failed password" in line:
            match = re.search(r"from (\d+\.\d+\.\d+\.\d+)", line)

            if match:
                ip = match.group(1)
                failed_attempts[ip] += 1

print("===== SOC LOG ANALYSIS =====")

for ip, count in failed_attempts.items():
    print(f"IP Address: {ip} | Failed Attempts: {count}")

    if count >= 5:
    	print(f"[HIGH] Critical login activity from {ip}!")

    elif count >= 3:
    	print(f"[MEDIUM] Suspicious login activity from {ip}!")

    else:
    	print(f"[LOW] Normal failed login activity from {ip}.")
