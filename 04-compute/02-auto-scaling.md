---
title: "04.02 - Auto Scaling"
render_with_liquid: false
---

# 04.02 — Auto Scaling

Auto Scaling is how you keep your app tier healthy and right-sized automatically.

## 1) What Auto Scaling is

**EC2 Auto Scaling** automatically adjusts the number of EC2 instances in an **Auto Scaling Group (ASG)**.

ASG responsibilities:

- maintain desired capacity
- replace unhealthy instances
- scale out/in based on policies

## 2) Why Auto Scaling matters (production reality)

Auto Scaling solves two real problems:

- **traffic changes**: handle spikes without manual intervention
- **instance failure**: replace broken nodes automatically

If you run a single instance with no ASG, you don’t have real availability.

## 3) Where it fits in AcmeShop

AcmeShop app tier:

- ASG spans 2 AZs
- ALB routes traffic to healthy instances

This combination gives:

- high availability
- horizontal scaling

## 4) Key ASG concepts (the ones you must know)

### Desired / min / max

- **min**: floor capacity
- **desired**: target steady-state capacity
- **max**: ceiling capacity

### Launch template

Defines how instances are launched:

- AMI
- instance type
- subnets
- security groups
- IAM role
- user data

When you “deploy,” you’re often really updating the launch template and rolling instances.

### Health checks

ASG can use:

- EC2 status checks
- ALB target group health checks

Best practice for web apps:

- use ALB health checks so the ASG removes instances that are alive but not serving correctly

### Scaling policies

Common policy types:

- **target tracking**: keep a metric around a target (simple and effective)
- **step scaling**: scale in steps
- **scheduled scaling**: scale at known times

Advanced idea:

- choose metrics that represent user experience (request count, latency) rather than only CPU.

## 5) Deployments: instance refresh and graceful draining

In production, you will rotate instances for:

- new app version
- OS patches
- config changes

Important operational ideas:

- don’t kill instances without draining connections
- ensure the ALB stops sending traffic before termination

## 6) Stateless design (the ASG prerequisite)

Auto Scaling works best when app instances are stateless.

That means:

- no important data stored only on the instance disk
- session state stored in DB/cache (not on one server)

If instances are stateful, scaling and replacements break the app.

## 7) Common mistakes

- max capacity too low
- scaling only on CPU when the real bottleneck is DB/IO/latency
- broken health check path causes constant churn
- stateful app tier

## Summary

- ASG provides self-healing and scaling
- Combine ASG + ALB for resilient web applications
- Stateless app design is the key enabler

## Checkpoint questions

1) What do min/desired/max mean?
2) Why are ALB health checks often better than EC2 status checks?
3) What does stateless mean and why is it required for scaling?
4) Name 3 scaling policy types.
5) What can go wrong if your health check endpoint is unreliable?

## Hands-on (optional)

1) Define a `/health` endpoint for AcmeShop suitable for ALB health checks.
2) Choose a scaling metric for AcmeShop and explain why you chose it.

## Next

Next: [04.03 — EKS (Kubernetes on AWS)](03-eks.md)
