---
title: "01.01 - What Is AWS? (Cloud Basics)"
render_with_liquid: false
---

# 01.01 — What Is AWS? (Cloud Basics)

AWS is a platform that lets you build systems by combining managed building blocks. The big learning goal is not “memorize services,” it’s “understand how real systems are designed, secured, and operated on AWS.”

## 1) What AWS is (simple and accurate)

**AWS (Amazon Web Services)** is a cloud platform that provides on-demand services such as:

- networking (VPC)
- identity and access (IAM)
- compute (EC2, EKS)
- storage (S3, EBS)
- databases (RDS)
- observability and auditing (CloudWatch, CloudTrail)

Instead of buying servers and building a data center, you provision what you need, when you need it.

## 2) What “cloud” actually means

Cloud is not “magic computers.” Cloud means:

- AWS runs and secures the physical data centers
- you rent infrastructure and managed services
- everything is configured through APIs (console/CLI/SDK)

Key shift:

- the “hardware problem” becomes an “architecture and configuration problem.”

## 3) IaaS vs managed services vs SaaS

These are levels of abstraction:

- **IaaS**: you manage the OS/runtime (example: EC2)
- **managed services / PaaS-like**: AWS manages more, you manage app/data (example: RDS)
- **SaaS**: you just use the product (example: GitHub)

As services become more managed:

- you manage less infrastructure
- you still own security configuration and data responsibility

## 4) Why companies use AWS (and the trade-offs)

Reasons:

- speed: provision in minutes
- elasticity: scale with demand
- reliability: multi-AZ design reduces outages
- global reach: deploy closer to users
- pay-as-you-go: align spend to usage

Trade-offs:

- complexity shifts into configuration and design
- cost mistakes can happen quickly without guardrails

## 5) The AWS mental model (how services fit together)

Use this map to avoid random memorization:

Account → Region → VPC → Subnets → Routes → Security → Compute/Storage/DB → Observability

If you can place a service on this map, you can reason about it.

## 6) Our reference architecture: AcmeShop

We map every service to one system:

User → DNS (Route 53) → Load Balancer (ALB) → App (EC2/ASG or EKS) → DB (RDS) → Response

Supporting services:

- S3 stores product images/exports
- CloudWatch collects metrics/logs and triggers alarms
- CloudTrail records who changed what in AWS

## 7) How you interact with AWS

Three main interfaces:

- console (learning)
- CLI (automation)
- SDK (apps/tools)

Advanced reality:

- everything is API-driven

Infrastructure as Code (IaC) is common in real teams, but fundamentals come first.

## 8) What skills you’re building in this course

- networking (VPC, subnets, routes)
- identity (IAM policies, roles)
- resilience (multi-AZ, health checks)
- scaling (load balancing, Auto Scaling)
- operations (monitoring, auditing)

## 9) Common beginner mistakes

- treating AWS like a single server and ignoring availability
- thinking “private subnet” alone means secure
- using long-lived keys where roles should be used
- creating resources without understanding cost implications

## Summary

- AWS is a platform of services you combine to build systems
- cloud shifts work from hardware to architecture, security, and operations
- AcmeShop is our consistent system model

## Checkpoint questions

1) In your own words, what is AWS?
2) IaaS vs managed service: give an AWS example of each.
3) Name 3 reasons companies move to AWS and 2 trade-offs.
4) Say the AcmeShop traffic flow in one line.
5) What does “API-driven infrastructure” imply for automation?

## Hands-on (optional)

1) Write the mental model: account → region → VPC → ...
2) Pick one AWS service you know and explain where it fits in that model.

## Next

Next: [01.02 — Regions and Availability Zones](02-regions-and-availability-zones.md)
