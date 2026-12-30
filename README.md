# 18 · Pod simulator

Simulate pod scheduling and readiness locally. **Passed (simulation).** [Demo and acceptance output](EVIDENCE.md)

[Implementation](demo.py) · [Acceptance source](test_demo.py) · [Portfolio](https://ceyit-amine.github.io/Portfolio/#portfolio)

## Architecture

~~~mermaid
flowchart LR
    N0["Pod spec"] --> N1["Scheduler"] --> N2["Simulated kubelet"] --> N3["Status"]
~~~

## Installation and usage

Use Python 3.11 or later with the standard library. No packages to install. Run commands from this folder. The real guest procedure is in [VM-LAB.md](VM-LAB.md).

### Windows PowerShell

~~~powershell
# Demo
python demo.py

# Acceptance
python -m unittest -v
~~~

### Linux / WSL

~~~bash
# Demo
python3 demo.py

# Acceptance
python3 -m unittest -v
~~~


## Lab exercise

Read pod.json and follow two scheduling attempts against 150 millicores. See VM-LAB.md for the isolated guest setup and real pod check.

**Acceptance goal** — check ready pod and unschedulable request. The execution record contains the commands, terminal output and exit codes.

## What I learned

Scheduling reserves capacity before readiness. A second identical pod can remain pending even when the first succeeds.

## Security and limitations

SIMULATION ONLY. No hypervisor or guest was configured. CPU requests must use millicores. Image matching stands in for kubelet readiness. No cluster credentials are used.

## Attribution

[kelseyhightower/kubernetes-the-hard-way](https://github.com/kelseyhightower/kubernetes-the-hard-way#readme) is the learning reference. This is an independent exercise with original source and fixtures. Upstream content remains under its own terms. See the [implementation reference](https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/).
