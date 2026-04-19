---
title: "AWS Fundamentals: 13 - EKS Basics"
render_with_liquid: false
---

# Lesson 13 — EKS Basics (Kubernetes on AWS)

This is a foundations lesson. You will not become a Kubernetes expert here, but you WILL understand what EKS is and why teams use it.

## 1) What it is

**EKS (Elastic Kubernetes Service)** is AWS-managed Kubernetes.

Kubernetes is a container orchestration platform that helps you:

- run containerized apps
- scale them
- roll out updates safely

EKS manages the Kubernetes control plane; you still manage workloads and cluster operations decisions.

## 2) Why it’s needed

When you have many services (microservices) you need:

- consistent deployment method
- service discovery and load balancing
- rolling updates
- autoscaling

Kubernetes provides a standard platform across environments.

## 3) Where it fits in AcmeShop

AcmeShop can evolve from:

- one app on EC2

to:

- multiple microservices running as containers on EKS

Traffic flow remains:

User → Route 53 → ALB → (EKS services/pods) → RDS

## 4) Kubernetes concepts you must know (beginner)

- **Cluster**: the whole Kubernetes environment
- **Control plane**: the “brain” (API server, scheduling decisions)
- **Node**: machine where containers run
- **Pod**: smallest runnable unit (one or more containers)
- **Deployment**: manages replicas of pods
- **Service**: stable networking endpoint inside cluster
- **Ingress**: HTTP routing into the cluster (often backed by ALB on AWS)

## 5) EKS architecture (intermediate)

EKS includes:

- managed control plane (AWS runs it)
- worker compute for pods:
  - EC2 nodes (managed node groups)
  - or serverless pods with Fargate (in some cases)

EKS still runs in your VPC:

- your subnet design, routing, and security still matter

## 6) Security model (advanced foundations)

EKS security has multiple layers:

- AWS IAM: who can access/operate the cluster
- Kubernetes RBAC: what users/services can do inside the cluster
- Pod/workload permissions:
  - commonly done with IAM roles for service accounts (IRSA)
- Network controls:
  - security groups
  - (optionally) Kubernetes network policies

## 7) When EKS is a good idea (and when it’s not)

Good fit:

- many services
- frequent deployments
- standardized platform needed

Not a good first step:

- you’re still learning basic networking/IAM
- you only have one small app

EKS is powerful, but it adds operational complexity.

## 8) Common mistakes beginners make

- Choosing EKS too early “because it sounds modern”
- Not understanding VPC/subnet/IAM foundations first
- Treating EKS as “fully managed so I don’t need to care”

## 9) Interview explanation

"EKS is AWS-managed Kubernetes. It’s used for orchestrating containerized applications with standardized deployments, scaling, and rolling updates. The control plane is managed by AWS, while worker nodes run on EC2 or Fargate. Security involves IAM for cluster access, Kubernetes RBAC for in-cluster permissions, and workload-level permissions often via IAM roles for service accounts."

## Summary

- EKS = managed Kubernetes control plane
- It’s used when you need container orchestration and standardization
- It still relies on VPC + IAM fundamentals

## Checkpoint questions

1) What problem does Kubernetes/EKS solve compared to “just EC2”?
2) Name 3 Kubernetes objects and what they do.
3) What are the two major permission layers in EKS (AWS vs Kubernetes)?
4) When would you avoid EKS?

## Next

Next: [Lesson 14 — S3 (Object Storage) Deep Dive](14-s3.md)
