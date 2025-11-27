#!/usr/bin/env python3
import re

file_path = "/home/kali/Desktop/gg_test/perf.data.txt"
pid = 3463
size = 4000
write_file = f"{pid}_{size}.txt"

timestamp_pattern = re.compile(r"\s+\S+\s+(\d+)\s+\[\d+\]\s+([\d\.]+):")

entries = []
with open(file_path, "r") as f:
    for line in f:
        match = timestamp_pattern.search(line)
        if match:
            line_pid = int(match.group(1))
            timestamp = float(match.group(2))
            entries.append((line_pid, timestamp, line.strip()))

total_diff = 0.0
switch_count = 0

with open(write_file, "w") as out:
    for i in range(len(entries)):
        curr_pid, curr_ts, curr_line = entries[i]
        if curr_pid == pid:
            if i < len(entries) - 1:
                next_ts = entries[i + 1][1]
                diff = next_ts - curr_ts
            else:
                diff = 0.0
            total_diff += diff
            switch_count += 1
            out.write(f"{curr_line}   context_diff={diff:.12f}\n")

print(f"[+] Context switch diffs (PID={pid}) written to {write_file}")
print(f"[+] Total context switches counted: {switch_count}")
print(f"[+] Sum of all context_diff values: {total_diff:.12f} seconds")
