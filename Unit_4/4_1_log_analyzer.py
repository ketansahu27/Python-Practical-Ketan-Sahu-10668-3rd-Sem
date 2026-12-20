"""
Name: Ketan Sahu
Roll Number: 10668-3rd-Sem
Unit: 4
Question Number: 4.1
Title: Multi-File Log Analyzer & Report Generator
"""

from collections import Counter
from datetime import datetime

SAMPLE_LOGS = [
    ("INFO", "Server started successfully"),
    ("INFO", "User login completed"),
    ("WARNING", "High memory usage detected"),
    ("ERROR", "Database connection failed"),
    ("INFO", "Database connection restored"),
    ("INFO", "User requested dashboard"),
    ("WARNING", "Slow response from payment service"),
    ("INFO", "Payment request received"),
    ("ERROR", "Payment processing failed"),
    ("INFO", "Retrying payment request"),
    ("INFO", "Payment completed successfully"),
    ("WARNING", "Disk space running low"),
    ("INFO", "Scheduled backup started"),
    ("INFO", "Scheduled backup completed"),
    ("ERROR", "Backup verification failed"),
    ("INFO", "Administrator notified"),
    ("WARNING", "CPU usage above threshold"),
    ("INFO", "Health check passed"),
    ("INFO", "New user registered"),
    ("ERROR", "Authentication token expired"),
    ("INFO", "Session closed"),
    ("WARNING", "Network latency increased"),
]

def create_sample_log(filename="server.log"):
    with open(filename, "w", encoding="utf-8") as file:
        for index, (level, message) in enumerate(SAMPLE_LOGS):
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            file.write(f"{timestamp} {level} {message} (event {index + 1})\n")

def analyze_log(filename="server.log"):
    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()

    word_counter = Counter()
    severity_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    for line in lines:
        parts = line.split()
        if len(parts) >= 3:
            level = parts[2]
            if level in severity_counts:
                severity_counts[level] += 1
            word_counter.update(word.strip(".,:;()[]").lower() for word in parts[3:])

    total_words = sum(len(line.split()) for line in lines)
    total_characters = sum(len(line) for line in lines)
    top_words = word_counter.most_common(5)

    report = [
        "SERVER LOG ANALYSIS REPORT",
        "=" * 35,
        f"Total lines: {len(lines)}",
        f"Total words: {total_words}",
        f"Total characters: {total_characters}",
        "",
        "Severity counts:",
    ]
    report.extend(f"{level}: {count}" for level, count in severity_counts.items())
    report.append("\nTop 5 frequent words:")
    report.extend(f"{word}: {count}" for word, count in top_words)

    with open("report.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(report))
    with open("audit.txt", "a", encoding="utf-8") as file:
        file.write(f"Report generated at {datetime.now().isoformat(timespec='seconds')}\n")

    print("\n".join(report))
    print("\nSaved report.txt and appended audit.txt")

if __name__ == "__main__":
    create_sample_log()
    analyze_log()
