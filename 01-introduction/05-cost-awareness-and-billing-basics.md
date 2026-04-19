---
title: "01.05 - Cost Awareness and Billing Basics"
render_with_liquid: false
---

# 01.05 — Cost Awareness and Billing Basics

Cloud’s biggest advantage (elastic, pay-as-you-go) can also be its biggest risk: costs can grow quickly if you don’t design guardrails.

## 1) Why cost awareness is a core skill

In traditional data centers you buy capacity upfront.

In AWS you can:

- create resources in minutes
- scale them automatically
- accidentally leave them running

So cost control becomes part of engineering discipline.

## 2) How AWS pricing works (the common dimensions)

Most AWS bills are a combination of:

- **time** (hours/seconds running)
- **capacity** (instance size, storage GB)
- **requests** (API calls, reads/writes)
- **data transfer** (especially out to the internet)

You don’t need to memorize prices, but you must understand what actions create ongoing cost.

## 3) The “surprise bill” patterns to learn early

Common cost surprises:

- **idle compute**: EC2/RDS running 24/7 in dev
- **NAT gateway costs**: hourly cost + data processing costs (often underestimated)
- **data transfer out**: internet egress can dominate bills
- **logs without retention**: CloudWatch Logs kept forever
- **snapshots without cleanup**: EBS snapshots accumulate
- **Multi-AZ everywhere by default**: good for prod, expensive for dev if not needed
- **S3 requests**: high request volume can add up

The pattern is consistent:

- a small “per hour” cost becomes large when it runs for weeks

## 4) Cost guardrails (how mature teams avoid surprises)

### Budgets and alerts

Set budgets and alerts so you learn early, not after the bill arrives.

### Cost Explorer

Use Cost Explorer to answer:

- what changed since last week?
- which service is growing fastest?

### Tagging and cost allocation

Tags help attribute cost to:

- environment (dev/prod)
- team
- application

Without tags, cost ownership becomes unclear.

### Commitments (advanced awareness)

Organizations reduce steady-state costs using:

- Savings Plans / Reserved capacity
- Spot (for interruptible workloads)

You don’t need these on day 1, but you should know the concepts.

## 5) AcmeShop: cost-aware design choices

Cost-aware defaults:

- keep dev/test environments smaller and turn them off when not needed
- use lifecycle policies for logs/exports
- use CloudFront for static asset delivery (can reduce origin and egress pressure)
- consider VPC endpoints for AWS services to reduce NAT usage in private subnets

Balance cost and reliability:

- prod usually needs multi-AZ and backups
- dev may not, depending on goals

## 6) Habits that prevent waste

- set log retention policies
- clean up snapshots you don’t need
- review costs weekly (10 minutes)
- treat cost as a non-functional requirement (like security)

## 7) Common mistakes

- no budgets/alerts
- leaving large instances running in dev
- adding NAT gateways and never reviewing data processing costs
- collecting logs forever “just in case”

## Summary

- AWS cost is driven by time, capacity, requests, and data transfer
- surprises come from resources that run continuously or generate high traffic
- budgets + tagging + retention policies are foundational guardrails

## Checkpoint questions

1) Name 4 major cost drivers in AWS.
2) Why can NAT gateways create surprise bills?
3) What is the risk of “infinite log retention”?
4) Name 3 guardrails you would set up in a new AWS account.
5) Which environments (dev/prod) should have Multi-AZ by default and why?

## Hands-on (optional)

1) List 5 resources in AcmeShop that have ongoing cost if you leave them running.
2) Define a tagging standard for AcmeShop (at least environment + team + app).
3) Propose a log retention policy for dev vs prod.

## Next

Next: [02.01 — VPC (Your Network Boundary)](../02-networking/01-vpc.md)
