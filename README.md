# AWS Fundamentals (Beginner → Advanced)

This repository is a structured AWS course that teaches **from absolute beginner to advanced practical understanding**, using one consistent real-world architecture.

## The single architecture (AcmeShop)

We will map every service to one system:

**AcmeShop** (an e-commerce web application)

Always-on traffic flow (memorize):

User → DNS (Route 53) → Load Balancer → App (Compute) → Database (RDS) → Response

Always-on infrastructure layout (memorize):

Account → Region → VPC → Subnets → Routes → Security → Compute/Storage/DB → Observability

## How to study

- Learn **one topic at a time** (one lesson per file)
- At the end of every lesson, answer the **checkpoint questions** (3–5)
- Revisit the AcmeShop traffic flow after each lesson

## Course structure

- `01-introduction/` → Cloud basics + AWS basics
- `02-networking/` → VPC fundamentals (public/private) + routing
- `03-security/` → IAM + network security controls
- `04-compute/` → EC2 + Auto Scaling + EKS foundations
- `05-storage/` → S3 + EBS
- `06-database/` → RDS
- `07-traffic/` → ALB + Route 53
- `08-observability/` → CloudWatch + audit visibility
- `09-architecture/` → end-to-end architecture + HA/FT/scaling

## Table of contents

### 01) Introduction

- [01.01 — What Is AWS?](01-introduction/01-what-is-aws.md)
- [01.02 — Regions and Availability Zones](01-introduction/02-regions-and-availability-zones.md)
- [01.03 — AWS Accounts and Access](01-introduction/03-aws-accounts-and-access.md)
- [01.04 — Shared Responsibility Model](01-introduction/04-shared-responsibility-model.md)
- [01.05 — Cost Awareness and Billing Basics](01-introduction/05-cost-awareness-and-billing-basics.md)

### 02) Networking

- [02.01 — VPC](02-networking/01-vpc.md)
- [02.02 — Subnets](02-networking/02-subnets.md)
- [02.03 — Route Tables](02-networking/03-route-tables.md)
- [02.04 — Internet Gateway](02-networking/04-internet-gateway.md)
- [02.05 — NAT Gateway](02-networking/05-nat-gateway.md)
- [02.06 — VPC Endpoints](02-networking/06-vpc-endpoints.md)

### 03) Security

- [03.01 — IAM](03-security/01-iam.md)
- [03.02 — IAM Policy Evaluation + Conditions](03-security/02-iam-policy-evaluation-and-conditions.md)
- [03.03 — IAM Roles + STS](03-security/03-iam-roles-and-sts.md)
- [03.04 — Security Groups](03-security/04-security-groups.md)
- [03.05 — NACLs](03-security/05-nacls.md)

### 04) Compute

- [04.01 — EC2](04-compute/01-ec2.md)
- [04.02 — Auto Scaling](04-compute/02-auto-scaling.md)
- [04.03 — EKS](04-compute/03-eks.md)

### 05) Storage

- [05.01 — S3](05-storage/01-s3.md)
- [05.02 — EBS](05-storage/02-ebs.md)

### 06) Database

- [06.01 — RDS](06-database/01-rds.md)
- [06.02 — RDS HA, Backups, and Replicas](06-database/02-rds-ha-backups-and-replicas.md)

### 07) Traffic

- [07.01 — Load Balancers (ALB)](07-traffic/01-load-balancer.md)
- [07.02 — Route 53](07-traffic/02-route53.md)
- [07.03 — Route 53 Routing Policies](07-traffic/03-route53-routing-policies.md)
- [07.04 — Private DNS and Route 53 Resolver](07-traffic/04-private-dns-and-route53-resolver.md)

### 08) Observability

- [08.01 — CloudWatch](08-observability/01-cloudwatch.md)
- [08.02 — CloudTrail and Auditing](08-observability/02-cloudtrail-and-auditing.md)

### 09) Architecture

- [09.01 — End-to-End Architecture](09-architecture/01-end-to-end-architecture.md)
- [09.02 — HA, Fault Tolerance, and Scaling](09-architecture/02-ha-ft-scaling.md)

## Start here

Start with:

- [01-introduction/01-what-is-aws.md](01-introduction/01-what-is-aws.md)


