import psutil
import joblib
import torch
import torch.nn as nn
import numpy as np

class FNNModel(nn.Module):
    def __init__(self, input_dim, hidden_dim, output_dim):
        super(FNNModel, self).__init__()
        self.fc1 = nn.Linear(input_dim, hidden_dim)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(hidden_dim, output_dim)

    def forward(self, x):
        x = self.fc1(x)
        x = self.relu(x)
        return self.fc2(x)

resource_feats = ['CPU_Usage_%', 'Threads', 'VmRSS', 'VmSize', 'Scheduling_Policy', 'Nice', 'Priority', 'State', 'se.load.weight']
interactivity_feats = ['CPU_Usage_%', 'Threads', 'VmRSS', 'VmSize', 'Scheduling_Policy', 'Nice', 'Priority', 'State', 'se.load.weight']
priority_feats = ['Priority', 'Nice', 'se.load.weight', 'Threads']
execution_feats = ['Scheduling_Policy', 'Priority', 'Nice', 'VmRSS', 'VmSize', 'Threads', 'CPU_Usage_%', 'se.load.weight', 'State']

resource_model = joblib.load('resource_model.pkl')
interactivity_model = joblib.load('interactivity_model.pkl')
priority_model = joblib.load('priority_model.pkl')
execution_model = joblib.load('execution_model.pkl')

fnn_model = FNNModel(input_dim=2, hidden_dim=16, output_dim=2)
fnn_model.load_state_dict(torch.load('fnn_model.pth'))
fnn_model.eval()

def get_process_features(pid):
    p = psutil.Process(pid)
    with p.oneshot():
        cpu_usage = p.cpu_percent(interval=0.1)
        mem_info = p.memory_info()
        threads = p.num_threads()
        nice = p.nice()
        try:
            policy = p.sched_getscheduler()
        except Exception:
            policy = 0
        state = 1 if p.status() == psutil.STATUS_RUNNING else 0
        priority = p.nice()
        se_load_weight = threads * cpu_usage * 0.1
        return {
            'CPU_Usage_%': cpu_usage,
            'Threads': threads,
            'VmRSS': mem_info.rss / 1024,
            'VmSize': mem_info.vms / 1024,
            'Scheduling_Policy': policy,
            'Nice': nice,
            'Priority': priority,
            'State': state,
            'se.load.weight': se_load_weight
        }

def get_model1_score(pid):
    feats = get_process_features(pid)
    r_input = np.array([[feats[f] for f in resource_feats]])
    i_input = np.array([[feats[f] for f in interactivity_feats]])
    p_input = np.array([[feats[f] for f in priority_feats]])
    e_input = np.array([[feats[f] for f in execution_feats]])
    r_score = resource_model.predict(r_input)[0]
    i_score = interactivity_model.predict(i_input)[0]
    p_score = priority_model.predict(p_input)[0]
    e_score = execution_model.predict(e_input)[0]
    return (r_score + i_score + p_score + e_score) / 4.0

def get_model2_score(avg_cpu_usage, avg_mem_usage):
    x = torch.tensor([[avg_cpu_usage, avg_mem_usage]], dtype=torch.float32)
    with torch.no_grad():
        return fnn_model(x).item()

def get_combined_score(pid, avg_cpu_usage, avg_mem_usage):
    score1 = get_model1_score(pid)
    score2 = get_model2_score(avg_cpu_usage, avg_mem_usage)
    return (score1 + score2) / 2.0
