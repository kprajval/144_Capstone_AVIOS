import torch
import torch.nn as nn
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

add_safe_globals([Model1])
add_safe_globals([Model2])

def predict(cpu, mem):
    model1 = torch.load('model1.pth', weights_only=False)
    model1.eval()
    model2 = torch.load('model2.pth', weights_only=False)
    model2.eval()

    test_data = torch.tensor([[cpu, mem]], dtype=torch.float32)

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
        mean_sched, std_sched = 1.263550, 0.953833

        priority_real = priority_norm * std_priority + mean_priority
        exec_time_real = execution_time_norm * std_exec + mean_exec
        sched_class_real = scheduling_class_norm * std_sched + mean_sched

    print(f"Priority: {priority_real:.3f}")
    print(f"Execution Time: {exec_time_real:.3f}")
    print(f"Scheduling Class: {sched_class_real:.3f}")

    return priority_real, exec_time_real, sched_class_real

if __name__ == '__main__':
    priority, exec_time, sched_class = predict()