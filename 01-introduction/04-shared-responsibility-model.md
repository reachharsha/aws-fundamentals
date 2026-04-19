---
title: "01.04 - Shared Responsibility Model"
render_with_liquid: false
---

# 01.04 — Shared Responsibility Model (SRM)

This concept prevents many security mistakes.

## 1) What it is

Security in AWS is **shared**:

- AWS is responsible for **security of the cloud**
- You are responsible for **security in the cloud**

## 2) What AWS is responsible for (of the cloud)

AWS handles:

- physical data centers
- hardware and networking equipment
- foundational infrastructure services

You do not manage the physical building.

## 3) What you are responsible for (in the cloud)

You control and must secure:

- IAM permissions (who can do what)
- network rules (security groups, NACLs)
- data protection (encryption choices)
- OS patching strategy (especially for EC2)
- application security (bugs, auth, secrets)

You also own operational safety:

- backup and recovery planning
- monitoring and alerting
- logging and audit readiness

## 4) AcmeShop examples (practical)

### Example A: S3 bucket

- AWS: runs S3 infrastructure
- You: decide if bucket is public/private, encryption, access policies

### Example B: EC2 instance

- AWS: provides the compute infrastructure
- You: patch the OS, configure firewall rules, secure SSH access, harden the app

### Example C: RDS database

- AWS: runs managed DB service
- You: choose private subnets, security group rules, backups/retention, credentials handling

## 5) Beginner vs advanced responsibilities

Beginner responsibilities are mostly configuration:

- keep resources private by default
- use least privilege IAM
- don’t open ports to the world

Advanced responsibilities include:

- threat modeling and logging
- rotation of secrets/keys
- incident response readiness
- compliance controls (retention, access auditing)

## 6) Responsibility varies by service type (IaaS vs managed)

Your responsibility changes based on the service model.

Examples:

- EC2 (IaaS): you own OS patching, hardening, runtime configuration
- RDS (managed DB): AWS manages more operations, but you still own network placement, access, and data safety
- S3 (managed storage): AWS runs the service, you own access policies and exposure risk

The more “managed” the service, the less infrastructure you manage — but misconfiguration is still your responsibility.

## 7) Common mistakes beginners make

- Assuming AWS automatically secures everything
- Putting a database in a public subnet
- Granting `AdministratorAccess` to everything forever

- Not enabling audit/monitoring early
- Assuming “private subnet” equals “secure”

## Summary

- AWS secures the infrastructure; you secure the configuration, access, and data
- Most AWS security incidents happen because of customer misconfiguration

## Checkpoint questions

1) Give 2 examples of “AWS responsibility” and 2 examples of “customer responsibility”.
2) In AcmeShop, what are 3 things you must secure yourself?
3) Why is misconfiguration such a common cloud problem?

## Next

Next: [01.05 — Cost Awareness and Billing Basics](05-cost-awareness-and-billing-basics.md)
