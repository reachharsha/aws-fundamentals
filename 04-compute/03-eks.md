---
title: "04.03 - EKS (Kubernetes)"
render_with_liquid: false
---

# 04.03 — EKS (Kubernetes on AWS)

EKS is Kubernetes on AWS. It’s powerful, but it adds operational complexity, so you should choose it intentionally.

## 1) What EKS is

**EKS (Elastic Kubernetes Service)** is AWS’s managed Kubernetes service.

Kubernetes is a container orchestration platform that:

- schedules containers
- scales replicas
- supports rolling updates
- provides service discovery

EKS manages the Kubernetes control plane.

You manage:

- worker nodes (or serverless compute)
- cluster add-ons
- workloads (deployments/services)

## 2) Why teams use Kubernetes/EKS

EKS is commonly chosen when you need:

- a consistent platform for many microservices
- standardized deployment workflows
- horizontal scaling of services
- portability of Kubernetes skills

You might avoid it if:

- you have a small app and want less operational overhead

## 3) Where EKS fits in AcmeShop

AcmeShop can evolve from:

- a monolith on EC2 + ASG

to:

- microservices on EKS

Traffic stays conceptually similar:

User → Route 53 → ALB → Kubernetes services → RDS

## 4) Kubernetes concepts you must know

Minimum vocabulary:

- **cluster**: the whole Kubernetes system
- **node**: a machine running pods
- **pod**: the smallest deployable unit (one or more containers)
- **deployment**: desired state and rolling updates
- **service**: stable networking to pods
- **ingress**: HTTP routing into the cluster (often via an ALB controller)

If you can explain these, you can learn the rest.

## 5) Networking reality (EKS is a VPC product)

EKS is not “outside your VPC.”

Your pods and nodes still rely on:

- subnets
- route tables
- NAT / VPC endpoints
- security groups

This is why VPC fundamentals are required before EKS.

## 6) Security layers (AWS vs Kubernetes)

EKS security has at least two layers:

- **AWS IAM**: who can manage the cluster and access AWS services
- **Kubernetes RBAC**: who can do what inside the cluster

Workloads that need AWS access should use role-based identity patterns rather than access keys.

## 7) Operations (what “managed” does not mean)

AWS manages the control plane, but you still own:

- Kubernetes upgrades (planning and execution)
- add-on versions (CNI, DNS, ingress controllers)
- workload reliability
- monitoring and incident response

EKS reduces some work, but it does not remove complexity.

## 8) Common mistakes

- Choosing EKS too early without foundations
- Treating EKS as “fully managed so I don’t need to care”
- Underestimating networking and IAM complexity

## Summary

- EKS is managed Kubernetes control plane + your nodes/workloads
- It’s excellent for microservices and standardized deployments
- It requires strong networking + IAM + operational maturity

## Checkpoint questions

1) What problem does Kubernetes solve?
2) Name 5 Kubernetes objects and what they do.
3) What are the two main permission layers (AWS vs Kubernetes)?
4) Why do VPC fundamentals matter for EKS?
5) When would you avoid EKS?

## Hands-on (optional)

1) Explain how an internet request reaches a pod in EKS (at a high level).
2) List 3 operational tasks you still own even with a managed control plane.

## Next

Next: [05.01 — S3 (Object Storage)](../05-storage/01-s3.md)
