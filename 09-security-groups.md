---
title: "AWS Fundamentals: 09 - Security Groups"
render_with_liquid: false
---

# Lesson 09 — Security Groups (Stateful Firewall)

## 1) What it is

A **Security Group (SG)** is a virtual firewall that controls network traffic to/from AWS resources.

Security groups are typically attached to:

- EC2 instances
- load balancers
- RDS databases

## 2) Why it’s needed

Even inside a private network, you must control who can talk to whom.

Security groups provide:

- least-privilege network access
- clear tier boundaries
- a primary defense layer for VPC resources

## 3) Where it fits in AcmeShop

AcmeShop uses security groups to enforce tier rules:

- Internet → ALB: allow 443
- ALB → App: allow only the app port
- App → DB: allow only DB port

## 4) How it works (beginner → advanced)

### Beginner: allow rules only

Security groups define **allow rules**.

There is no “deny rule” in security groups.

Anything not explicitly allowed is denied.

### Intermediate: security groups are stateful

Stateful means:

- if inbound traffic is allowed, return traffic is automatically allowed

This reduces the need to open extra ephemeral return ports.

### Intermediate: inbound vs outbound

- inbound rules control what can reach the resource
- outbound rules control what the resource can reach

Good practice:

- restrict inbound heavily
- keep outbound reasonable (don’t allow everything unless you must)

### Advanced: referencing security groups (best pattern)

Instead of allowing by IP, you can allow by **security group reference**.

Example concept:

- DB SG allows inbound from App SG

Benefit:

- you don’t hard-code changing IP addresses

## 5) A clean SG design for AcmeShop

You can think in 3 SGs:

1) `alb-sg`
   - inbound: 443 from `0.0.0.0/0`
   - outbound: to `app-sg` on app port

2) `app-sg`
   - inbound: app port from `alb-sg`
   - outbound: DB port to `db-sg`

3) `db-sg`
   - inbound: DB port from `app-sg`

This is tiered security.

## 6) Common mistakes beginners make

- Opening SSH (22) to the world
- Allowing DB port from `0.0.0.0/0`
- Using IP addresses instead of SG references when possible
- Thinking “private subnet” means “no need for SG rules”

## 7) Interview explanation

"Security groups are stateful virtual firewalls attached to AWS resources. I use them to enforce tiered access: internet to ALB on 443, ALB to app on the app port, and app to database on the DB port. I prefer referencing security groups instead of IP ranges to keep rules stable as instances scale and change."

## Summary

- SGs are the primary network firewall for resources
- They are stateful and allow-based
- Use SG references for tier-to-tier traffic

## Checkpoint questions

1) What does “stateful” mean for a security group?
2) Why is SG reference better than allowing by IP in Auto Scaling?
3) What inbound rule should exist for the database tier?
4) Name 2 dangerous beginner security group mistakes.

## Next

Next: [Lesson 10 — NACLs (Stateless Subnet Firewall)](10-nacls.md)
