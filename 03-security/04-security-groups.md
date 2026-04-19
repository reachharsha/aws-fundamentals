---
title: "03.04 - Security Groups"
render_with_liquid: false
---

# 03.04 — Security Groups (Stateful Firewall)

Security groups are one of the most important day-to-day security controls in AWS. They are the default “micro perimeter” around your resources.

## 1) What a security group is

A **security group (SG)** is a stateful virtual firewall attached to **network interfaces** on resources such as:

- EC2
- ALB
- RDS
- interface endpoints

It controls:

- inbound traffic to the resource
- outbound traffic from the resource

## 2) The core behavior (allow-only + stateful)

Two critical properties:

- SGs have **allow rules only** (no explicit deny rules)
- SGs are **stateful**

Stateful means:

- if inbound traffic is allowed, the return traffic is automatically allowed

This is why security groups are easier than stateless firewalls.

## 3) How SG rules are written

Rules typically include:

- protocol (TCP/UDP)
- port or port range
- source/destination (CIDR or another SG)

Best practice for dynamic environments:

- use SG-to-SG rules instead of IPs

Because in Auto Scaling/Kubernetes:

- targets come and go
- IPs change

## 4) AcmeShop: clean tier isolation with SGs

The goal:

- internet can reach ALB only
- ALB can reach app only
- app can reach DB only

### Minimal SG model

1) **ALB SG**
   - inbound: 443 from `0.0.0.0/0`
   - outbound: app port to App SG

2) **App SG**
   - inbound: app port from ALB SG
   - outbound: DB port to DB SG

3) **DB SG**
   - inbound: DB port from App SG

This pattern remains correct whether your app tier is EC2 ASG or EKS.

## 5) Outbound rules (where production bugs happen)

Many teams restrict outbound for security.

That’s fine, but remember:

- outbound restrictions can break dependencies (DB, endpoints, external APIs)

If you harden egress, do it intentionally and test.

## 6) Troubleshooting: timeout vs refused

When connectivity fails:

- **timeout** often suggests:
  - SG/NACL blocked
  - route issue

- **connection refused** often suggests:
  - the app is not listening on that port
  - OS firewall/service misconfig

Use this to debug faster.

## 7) Common mistakes

- Opening SSH/RDP to the world (`0.0.0.0/0`)
- Allowing DB ports from the internet
- Using wide-open SGs “temporarily” and forgetting them
- Assuming private subnet means SGs don’t matter

## Summary

- SGs are stateful allow-only firewalls on resources
- Use SG references to enforce tier-to-tier access safely
- SGs are the primary network security control in most AWS designs

## Checkpoint questions

1) What does “stateful” mean for security groups?
2) Why are SG references better than IP rules for Auto Scaling?
3) What should be the ONLY inbound source to the database?
4) If traffic times out, what are 3 AWS-side things you check?
5) Why can restricting outbound rules cause unexpected failures?

## Hands-on (optional)

1) Write the exact inbound rules for ALB SG, App SG, and DB SG.
2) Explain why “DB open to the internet” is one of the highest-risk mistakes.

## Next

Next: [03.05 — NACLs](05-nacls.md)
