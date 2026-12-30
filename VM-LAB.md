# Remaining work for real Kubernetes

No VM was created. Use an already approved hypervisor with an isolated private switch. Reserve one disposable Linux control plane VM (2 vCPU, 3 GiB) and one worker (2 vCPU, 2 GiB). Start with fresh snapshots. Keep host settings and existing clusters untouched.

1. Give both guests unique names and private addresses. Verify name resolution, time sync and guest-to-guest reachability. Keep the API private.
2. Inside guests only, prepare containerd with systemd cgroups, forwarding and the kernel modules required by your chosen CNI. Use matching supported kubeadm, kubelet and kubectl versions. Follow the [prerequisites](https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/install-kubeadm/).
3. In the control VM, run sudo kubeadm init with --apiserver-advertise-address set to its private IP and --pod-network-cidr matching the reviewed CNI manifest. Inspect /etc/kubernetes/manifests for etcd, API server, scheduler and controller-manager. Inspect certificates with sudo kubeadm certs check-expiration. Keep admin config in that VM.
4. Follow the [cluster guide](https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/) to install the reviewed CNI. Enter the generated join command privately on the worker. Never save tokens or kubeconfigs here.
5. On the control VM only, using that cluster's admin context, run the following. Check the worker name and readiness. Inspect describe output if scheduling stalls.

~~~sh
kubectl get nodes -o wide
kubectl apply -f pod.json
kubectl wait --for=condition=Ready pod/portfolio-probe --timeout=120s
kubectl get pod portfolio-probe -o wide
kubectl delete -f pod.json
~~~

Power off both guests. A simulation pass proves nothing about a real cluster.
