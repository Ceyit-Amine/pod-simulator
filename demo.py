import json
from pathlib import Path


def schedule(pod, capacity):
    containers = pod["spec"]["containers"]
    demand = sum(int(c["resources"]["requests"]["cpu"].removesuffix("m"))
                 for c in containers)
    events = ["Pending"]
    for node in sorted(capacity):
        if capacity[node] >= demand:
            capacity[node] -= demand
            events.extend(["Scheduled", "Pulling (simulated)", "Running"])
            if all(c["image"] == "registry.k8s.io/pause:3.10" for c in containers):
                events.append("Ready")
            return node, events
    return None, events + ["Insufficient cpu"]


def sample():
    return json.loads(Path("pod.json").read_text())


if __name__ == "__main__":
    capacity = {"worker": 150}
    for _ in range(2):
        print("SIMULATION", schedule(sample(), capacity))
