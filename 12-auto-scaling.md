---
title: "AWS Fundamentals: 12 - Auto Scaling"
render_with_liquid: false
---

# Lesson 12 — Auto Scaling (Scale + Self-Heal) Deep Dive

## 1) What it is

**EC2 Auto Scaling** automatically adjusts the number of EC2 instances.

The main component is an **Auto Scaling Group (ASG)**.

## 2) Why it’s needed

Production reality:

- traffic changes throughout the day
- instances fail
- deployments happen

Auto Scaling helps you:

- scale out during load
- replace unhealthy instances automatically
- maintain baseline capacity across AZs

## 3) Where it fits in AcmeShop

AcmeShop app tier:

- runs in an ASG across 2 AZs
- ALB sends traffic to the ASG targets

## 4) How it works (beginner → advanced)

### Beginner: ASG capacity settings

An ASG has:

- **min** (never go below)
- **desired** (target number)
- **max** (never exceed)

It also uses a **launch template** to create instances.

### Intermediate: health checks and replacement

ASG can use:

- EC2 health checks
- Load Balancer health checks (recommended when behind ALB)

If an instance is unhealthy:

- ASG terminates it and launches a replacement

### Intermediate: scaling policies

Common scaling strategies:

- **Target tracking** (example: keep CPU around 50%)
- **Step scaling** (scale by X when threshold exceeded)
- **Scheduled scaling** (scale up every day at 9 AM)

### Advanced: rolling updates without downtime

Important advanced features:

- **Instance refresh** (replace instances gradually)
- **Warm-up/cooldown** (avoid scaling too fast)
- **Lifecycle hooks** (run actions before terminate/after launch)

These are critical in real production.

## 5) Key design choices (AcmeShop)

### Multi-AZ by default

You want instances spread across AZs.

If one AZ has issues, the other still serves traffic.

### Stateless app design

ASG replaces instances at any time.

So your app should be **stateless**:

- store state in RDS
- store files in S3

## 6) Common mistakes beginners make

- Setting `max` too low so it can’t scale
- Scaling on CPU only and missing real bottlenecks
- Not using ALB health checks
- Storing important data on the instance disk

## 7) Interview explanation

"I deploy the application tier in an Auto Scaling Group across multiple AZs. The ASG maintains desired capacity, replaces unhealthy instances, and scales based on CloudWatch metrics. Traffic is routed via an ALB target group, and updates can be rolled out using instance refresh to avoid downtime."

## Summary

- ASG provides elasticity and self-healing
- Works best with stateless app servers behind an ALB
- Multi-AZ placement is a core availability pattern

## Checkpoint questions

1) What are min/desired/max in an ASG?
2) Why are load balancer health checks important?
3) What does “stateless app servers” mean and why does ASG require it?
4) Name 2 advanced ASG features that help safe deployments.

## Next

Next: [Lesson 13 — EKS Basics (Kubernetes on AWS)](13-eks-basics.md)
