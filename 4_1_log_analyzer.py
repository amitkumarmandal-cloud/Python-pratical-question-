# Name: Amit Kumar Mandal
# ERP/Roll No: 10169
# Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime

log_lines = [
    "2026-12-20 09:00:00 INFO Server started successfully",
    "2026-12-20 09:01:00 INFO User login successful",
    "2026-12-20 09:02:00 WARNING Disk space getting low",
    "2026-12-20 09:03:00 ERROR Database connection failed",
    "2026-12-20 09:04:00 INFO Request processed successfully",
    "2026-12-20 09:05:00 INFO User logout successful",
    "2026-12-20 09:06:00 WARNING High memory usage detected",
    "2026-12-20 09:07:00 INFO Backup started",
    "2026-12-20 09:08:00 INFO Backup completed successfully",
    "2026-12-20 09:09:00 ERROR File not found",
    "2026-12-20 09:10:00 INFO New request received",
    "2026-12-20 09:11:00 WARNING Network response is slow",
    "2026-12-20 09:12:00 INFO Request processed",
    "2026-12-20 09:13:00 INFO Server health check passed",
    "2026-12-20 09:14:00 ERROR Authentication failed",
    "2026-12-20 09:15:00 INFO User login successful",
    "2026-12-20 09:16:00 INFO Data export completed",
    "2026-12-20 09:17:00 WARNING CPU usage is high",
    "2026-12-20 09:18:00 INFO Server running normally",
    "2026-12-20 09:19:00 INFO Request processed successfully"
]

with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(log_lines) + "\n")

with open("server.log", "r", encoding="utf-8") as file:
    content = file.read()

lines = content.splitlines()
words = content.split()
severity = {level: sum(level in line for line in lines)
            for level in ("INFO", "WARNING", "ERROR")}
word_counts = Counter(word.strip(".,:;!?").lower() for word in words)
top_words = word_counts.most_common(5)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 30,
    f"Total lines: {len(lines)}",
    f"Total words: {len(words)}",
    f"Total characters: {len(content)}",
    "Severity counts:"
]
report.extend(f"  {level}: {count}" for level, count in severity.items())
report.append("Top 5 frequent words:")
report.extend(f"  {word}: {count}" for word, count in top_words)

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

with open("audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Analysis executed at: {datetime.now().isoformat(timespec='seconds')}\n")

print("\n".join(report))
print("\nCreated server.log, report.txt and updated audit.txt")
