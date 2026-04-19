---
title: "AWS Fundamentals: 00 - START HERE"
render_with_liquid: false
---

# AWS Fundamentals (Absolute Beginner → Advanced Foundations)

This course is designed for someone starting from **zero**.

You will learn AWS by mapping every concept to one real architecture.

## The one architecture we will use for EVERYTHING

Company: **AcmeShop** (an e-commerce web app)

What it needs:

- A public website/API for users
- Application servers to run business logic
- A relational database for orders/users
- Object storage for product images
- Monitoring/alerts so you can operate it

Always-on traffic flow (memorize this):

User → DNS (Route 53) → Load Balancer → App (Compute) → Database (RDS) → Response

Always-on infrastructure layout (memorize this):

Account → Region → VPC → Subnets → Routes → Security → Compute/Storage/DB → Observability

## How to study

Rules:

1) **One topic per lesson**
2) At the end of every lesson, answer the **checkpoint questions** (3–5)
3) Do not rush: AWS becomes easy when the mental model is correct

You don’t need to build anything in AWS to understand the concepts. You can do hands-on later.

## What “Basics → Advanced” means in this course

AWS is huge. “Advanced” here means:

- you understand *how the service works*
- you can design it for real production needs (security, scaling, availability)
- you can explain tradeoffs and common failure modes

We will not try to list every feature AWS has ever shipped, but we will cover **every important concept you’ll actually use** for the services in this course.

## Course map (00 → 20)

Foundations:

- 01: What AWS is (Accounts, Regions/AZs, Global vs Regional, Shared Responsibility)
- 02: AcmeShop reference architecture + traffic flow

Networking (foundation):

- 03: VPC + CIDR (IP planning)
- 04: Subnets (public vs private)
- 05: Route Tables (routing logic)
- 06: Internet Gateway (public internet)
- 07: NAT Gateway (private outbound internet)

Security:

- 08: IAM (Users, Roles, Policies) — deep
- 09: Security Groups — deep
- 10: NACLs — deep

Compute:

- 11: EC2 — deep
- 12: Auto Scaling — deep
- 13: EKS basics — deep foundations

Storage & database:

- 14: S3 — deep
- 15: EBS — deep
- 16: RDS — deep

Traffic & routing:

- 17: Load Balancers (ALB) — deep
- 18: Route 53 — deep

Observability + capstone:

- 19: CloudWatch — deep
- 20: HA / FT / Scaling capstone (tie everything together)

## Next

Next: [Lesson 01 — What Is AWS? (Accounts, Regions/AZs, Shared Responsibility)](01-what-is-aws-accounts-regions-az.md)
