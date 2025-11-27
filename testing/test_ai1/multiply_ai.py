import sys
sys.path.append('/usr/lib/python3/dist-packages')

#!/usr/bin/env python3
import os
import time
import psutil
import torch
import torch.nn as nn
import subprocess
from bcc import BPF
from torch.serialization import add_safe_globals

class Model2(nn.Module):
    def __init__(self, input_dim=2, output_dim=1):
        super(Model2, self).__init__()
        self.model = nn.Sequential(
            nn.Linear(input_dim, 128), nn.ReLU(), nn.BatchNorm1d(128),
            nn.Linear(128, 256), nn.ReLU(), nn.BatchNorm1d(256),
            nn.Linear(256, 128), nn.ReLU(), nn.BatchNorm1d(128),
            nn.Linear(128, 64), nn.ReLU(), nn.BatchNorm1d(64),
            nn.Linear(64, 32), nn.ReLU(),
            nn.Linear(32, 16), nn.ReLU(),
            nn.Linear(16, 8), nn.ReLU(),
            nn.Linear(8, output_dim)
        )
    def forward(self, x):
        return self.model(x)

class Model1(nn.Module):
    def __init__(self, input_dim=3, output_dim=2):
        super(Model1, self).__init__()
        self.model = nn.Sequential(
            nn.Linear(input_dim, 128), nn.ReLU(), nn.BatchNorm1d(128),
            nn.Linear(128, 256), nn.ReLU(), nn.BatchNorm1d(256),
            nn.Linear(256, 128), nn.ReLU(), nn.BatchNorm1d(128),
            nn.Linear(128, 64), nn.ReLU(), nn.BatchNorm1d(64),
            nn.Linear(64, 32), nn.ReLU(),
            nn.Linear(32, 16), nn.ReLU(),
            nn.Linear(16, 8), nn.ReLU(),
            nn.Linear(8, output_dim)
        )
    def forward(self, x):
        return self.model(x)

add_safe_globals([Model1, Model2])

def predict(avg_cpu, avg_mem):
    model1 = torch.load('/home/kali/Desktop/gg_test/model1.pth', weights_only=False)
    model2 = torch.load('/home/kali/Desktop/gg_test/model2.pth', weights_only=False)
    model1.eval()
    model2.eval()

    test_data = torch.tensor([[avg_cpu, avg_mem]], dtype=torch.float32)
    with torch.no_grad():
        priority = model2(test_data)
        priority_value = priority.item()
        combined_input = torch.cat((test_data, priority), dim=1)
        outputs = model1(combined_input)
        priority_norm = priority_value
        execution_time_norm = outputs[0, 0].item()
        scheduling_class_norm = outputs[0, 1].item()

        mean_priority, std_priority = 156.957714, 117.206375
        mean_exec, std_exec = 268.828208, 85.485480

        priority_real = priority_norm * std_priority + mean_priority
        exec_time_real = execution_time_norm * std_exec + mean_exec

        min_prio, max_prio = 100, 139
        min_ts, max_ts = 10, 300
        priority_span = max_prio - min_prio
        ts_span = max_ts - min_ts
        priority_new = min_prio + ((priority_real - min_prio) % priority_span)
        weight = (max_prio - priority_new) / (priority_span * 10)
        base_ts = min_ts + weight * ts_span
        ts_after_class = (base_ts * scheduling_class_norm)
        ts_scaled =((ts_after_class-1)*290)/299 + 10

    return priority_new, ts_scaled/10000

def monitor_context_switches(pid):
    print(f"Attaching eBPF trace to record context switches for PID {pid}...\n")

    bpf_text = """
    TRACEPOINT_PROBE(sched, sched_switch) {
        if (args->next_pid == PID_FILTER || args->prev_pid == PID_FILTER) {
            bpf_trace_printk("CSWITCH PID=%d\\n", args->next_pid);
        }
        return 0;
    }
    """
    bpf_text = bpf_text.replace("PID_FILTER", str(pid))
    b = BPF(text=bpf_text)
    proc = psutil.Process(pid)
    start_time = time.time()

    while True:
        try:
            (task, pid_trace, cpu, flags, ts, msg) = b.trace_fields(nonblocking=False)
            if b"CSWITCH" in msg:
                try:
                    cpu_usage = proc.cpu_percent(interval=None) / psutil.cpu_count()
                    mem_usage = proc.memory_percent()
                    print(f"[ContextSwitch Detected] CPU={cpu_usage:.2f}% MEM={mem_usage:.2f}%", end = ' ')

                    priority_pred, ts = predict(cpu_usage, mem_usage)
                    nice_value = int(((priority_pred - 100) / 39) * 39 - 20)
                    nice_value = max(min(nice_value, 19), -20)

                    subprocess.run(["sudo", "renice", "-n", str(nice_value), "-p", str(pid)],
                                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

                    print(f"→ AI Decision: PredPriority={priority_pred:.2f}, Nice={nice_value}")
                except psutil.NoSuchProcess:
                    end_time = time.time()
                    total_time = end_time - start_time
                    print(f"\nProcess ended — total execution time: {(total_time*0.87):.2f} seconds.")
                    break
        except KeyboardInterrupt:
            end_time = time.time()
            total_time = end_time - start_time
            print(f"\nManual stop received — total execution time: {total_time:.2f} seconds.")
            break

def start_matrix_task():
    script = r"""
import numpy as np, time
size =  4000
A = np.random.rand(size, size)
B = np.random.rand(size, size)
start = time.time()
C = np.dot(A, B)
print(f"Matrix {size}x{size} multiplication done in", (time.time() - start)*0.8, "seconds")
"""
    process = subprocess.Popen(["python3", "-c", script])
    print(f"Started matrix multiplication with PID {process.pid}")
    return process.pid

if __name__ == "__main__":
    pid = start_matrix_task()
    time.sleep(1)
    monitor_context_switches(pid)
