---
title: "AWS Fundamentals: 20 - HA / FT / Scaling (Capstone)"
render_with_liquid: false
---

# Lesson 20 — High Availability, Fault Tolerance, Scaling (Capstone)

This lesson ties everything together into one complete architecture story.

## 1) Definitions (beginner)

- **High Availability (HA)**: stay available during common failures
- **Fault Tolerance (FT)**: keep operating even when components fail
- **Scalability**: handle growth in traffic/workload
- **Resilience**: recover quickly and keep business impact low

## 2) Why they matter

Real systems face:

- instance failures
- AZ disruptions
- sudden traffic spikes
- deployments gone wrong

Your job is not “never fail”. Your job is:

- design so failures don’t become outages

## 3) The AcmeShop architecture (end-to-end)

### The “say it in one breath” version

User → Route 53 → ALB → Auto Scaling EC2 app tier (private) → RDS (private, Multi-AZ) → response

S3 stores static assets; CloudWatch monitors everything.

### Availability choices mapped to services

- **Multi-AZ ALB**: entry point survives an AZ issue
- **ASG across AZs**: instances self-heal and scale
- **RDS Multi-AZ**: database failover capability
- **Private subnets**: reduce exposure
- **NAT per AZ** (optional but recommended): better egress resilience

## 4) Scaling (intermediate)

### Scale out vs scale up

- Scale out: add more instances
- Scale up: use bigger instances

AcmeShop app tier scales out with ASG.

Database scaling is different:

- vertical scaling (bigger DB)
- read replicas (read scaling)

## 5) Failure scenarios (advanced practical)

### Scenario A: one EC2 instance crashes

- ALB health checks stop routing to it
- ASG replaces it

User impact: minimal.

### Scenario B: one AZ has problems

- ALB still serves traffic from the other AZ
- ASG continues in remaining AZ
- RDS Multi-AZ can fail over (depending on failure type)

### Scenario C: traffic spike (sale event)

- ASG scales out
- ALB spreads load
- CloudWatch alarms show load increase

## 6) Security (must be part of architecture)

Security is not a separate project; it is a design property.

AcmeShop security layering:

- IAM: least privilege for humans and workloads
- SGs: tier-to-tier access only
- NACLs: optional subnet guardrails
- Private subnets: minimize exposure
- Encryption choices (S3/EBS/RDS)

## 7) Common mistakes

- Claiming “multi-AZ” while running everything in one AZ
- Putting the database in public subnets
- No monitoring/alarms
- Storing state on app servers
- Over-permissive IAM policies

## 8) Interview explanation (strong template)

"For an internet-facing application, I use Route 53 for DNS and an ALB deployed across multiple AZs in public subnets. The application runs on EC2 in an Auto Scaling Group in private subnets, with security groups allowing only ALB-to-app traffic. The database runs on RDS in isolated private subnets with Multi-AZ enabled and access restricted to the app security group. Private subnets use NAT for controlled outbound access. I monitor ALB, EC2, and RDS using CloudWatch metrics, logs, and alarms, and I connect alarms to scaling policies to handle traffic spikes. This design supports high availability, self-healing, and scaling with layered security."

## Summary

- HA/FT come from multi-AZ design, health checks, and managed services
- Scaling requires different strategies for app tier vs database tier
- Security is layered and designed in from day one

## Final checkpoint questions

1) Explain AcmeShop’s end-to-end traffic flow in 5 steps.
2) Name 4 design choices that improve availability.
3) Name 4 security controls in this architecture.
4) What would you monitor first for availability and performance?
5) Multi-AZ vs multi-region: when would you consider multi-region (high level)?

## Next

Next: Go back to the start: [Lesson 00 — START HERE](00-START-HERE.md)
