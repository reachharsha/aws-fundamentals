---
title: "AWS Fundamentals: 01 - What Is AWS? (Accounts, Regions, AZs)"
render_with_liquid: false
---

# Lesson 01 — What Is AWS? (Accounts, Regions, AZs)

## 1) What it is

**AWS (Amazon Web Services)** is a cloud platform that provides building blocks like:

- networking (VPC)
- security (IAM)
- compute (EC2)
- storage (S3/EBS)
- databases (RDS)
- monitoring (CloudWatch)

Instead of buying servers and building a data center, you rent these capabilities as needed.

## 2) Why it’s needed (problem it solves)

Traditional infrastructure problems:

- slow to buy and deploy hardware
- hard to scale quickly
- expensive to keep idle capacity
- hard to build high availability without multiple data centers

AWS helps you:

- scale up/down on demand
- pay only for what you use
- build resilient systems using Regions and AZs

## 3) The AWS account (beginner → advanced)

### Beginner: what an AWS account is

Everything you create lives inside an **AWS Account**.

Think of an AWS account as:

- a security boundary
- a billing boundary
- a resource boundary

### Beginner: root user vs normal admin

- **Root user** is the owner of the account (unlimited power).
- You should **not** use root for daily work.

Minimum safety:

- enable MFA on root
- create an admin identity for day-to-day work

### Intermediate: identity choices

For real organizations, a common approach is:

- **IAM Identity Center (SSO)** for human access
- **IAM Roles** for applications and automation

### Advanced: multi-account mindset

As you grow, you don’t put everything in one account.

Typical pattern:

- separate accounts for dev/test/prod
- separate accounts for shared networking/security

This reduces blast radius and improves governance.

## 4) Regions and Availability Zones (AZs)

### Region

A **Region** is a physical geographic area (example: Mumbai, Frankfurt, Sydney).

You choose a Region based on:

- latency to users
- data residency/compliance
- service availability
- cost

### Availability Zone (AZ)

An **Availability Zone** is a separate, isolated data center area inside a Region.

Key idea:

- An AZ failure should not take down your whole application.

When we say “multi-AZ architecture”, we mean:

- run app servers in at least 2 AZs
- place load balancer in multiple AZs
- use Multi-AZ database options

### Advanced: Local Zones and Edge

You may also hear:

- **Local Zones**: closer to a city for ultra-low latency workloads
- **Edge locations**: used by edge services (like CDN), not where you usually deploy VPCs

For this course, your main focus is **Region + AZ**.

## 5) Global vs Regional vs AZ-scoped services

This concept avoids many beginner mistakes.

- Some services are **global** (example: IAM)
- Many services are **regional** (example: EC2, RDS)
- Some resources are **AZ-scoped** (example: an EBS volume)

Practical rule:

If something “disappears” in the console, check your **Region selector**.

## 6) Shared Responsibility Model (must know)

Security is shared:

- AWS: **security of the cloud** (buildings, hardware, core infrastructure)
- You: **security in the cloud** (IAM permissions, network rules, encryption, patching, application security)

Example:

- AWS protects the data center
- You decide if your database is public or private, who can access it, and how credentials are managed

## 7) Where it fits in AcmeShop

Before any service exists, AcmeShop starts with decisions:

- which AWS account(s)?
- which Region?
- are we multi-AZ from day one?

## 8) Common mistakes beginners make

- Using the root user daily
- Forgetting to enable MFA
- Creating resources in the wrong Region
- Thinking AWS “automatically secures everything”

## 9) Interview explanation

"AWS is a cloud platform providing managed services for networking, security, compute, storage, databases, and observability. Workloads run inside AWS accounts in chosen Regions and AZs. High availability is achieved by designing across multiple AZs. Security follows the shared responsibility model: AWS secures the infrastructure; customers secure configuration, identities, data, and workloads."

## Summary

- AWS account is your starting boundary (security + billing)
- Regions and AZs exist so you can design for availability and latency
- Shared responsibility is non-negotiable

## Checkpoint questions

1) What is an AWS account and why is it important?
2) Region vs AZ: explain in your own words.
3) Give 2 examples of “AWS responsibility” and 2 of “your responsibility”.
4) Why is multi-AZ design important for production?

## Next

Next: [Lesson 02 — AcmeShop Reference Architecture + Traffic Flow](02-reference-architecture-traffic-flow.md)
