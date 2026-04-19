---
title: "AWS Fundamentals: 16 - RDS (Relational Database)"
render_with_liquid: false
---

# Lesson 16 — RDS (Relational Database Service) Deep Dive

## 1) What it is

**RDS** is a managed relational database service.

You can run common engines like:

- PostgreSQL
- MySQL

RDS manages many operational tasks (not all).

## 2) Why it’s needed

Most business applications need structured transactional data:

- users
- orders
- payments
- inventory

Databases require:

- backups
- patching
- monitoring
- high availability options

RDS reduces operational overhead compared to self-managed databases on EC2.

## 3) Where it fits in AcmeShop

AcmeShop stores transactional data in RDS:

- orders
- users
- product catalog data

RDS should live in:

- private DB subnets
- with strict security group rules

## 4) How it works (beginner → advanced)

### Beginner: the key components

When you create RDS you define:

- engine and version
- instance size
- storage
- subnet group (which subnets it can use)
- security group (who can connect)

### Intermediate: backups and maintenance

You must think about:

- automated backups and retention
- maintenance window (patching)

### Intermediate: Multi-AZ (availability)

**Multi-AZ** creates a standby in another AZ.

If the primary fails, RDS can fail over.

Important difference:

- Multi-AZ is about availability, not read scaling

### Intermediate: read replicas (read scaling)

Read replicas help scale reads.

Important difference:

- read replicas are typically for scaling reads and offloading traffic
- they are not the same thing as Multi-AZ

### Advanced: performance and operational maturity

Real production topics:

- connection limits and pooling
- slow query analysis
- monitoring DB metrics
- encryption at rest/in transit

## 5) Security basics (non-negotiable)

- place RDS in private subnets
- allow inbound only from app security group
- never open DB port to the internet
- manage credentials safely

## 6) Common mistakes beginners make

- Putting RDS in a public subnet
- Allowing `0.0.0.0/0` inbound on DB port
- No backup retention plan
- Confusing Multi-AZ with read scaling

## 7) Interview explanation

"RDS is a managed relational database service. I deploy it in private subnets with inbound access restricted to the application security group. I enable Multi-AZ for high availability and set backup retention and maintenance windows. For read scaling I use read replicas when needed, and I monitor database performance metrics and connections in CloudWatch."

## Summary

- RDS stores critical structured data
- Keep it private and tightly controlled
- Multi-AZ improves availability; replicas improve read scaling

## Checkpoint questions

1) Why should RDS almost always be in private subnets?
2) Multi-AZ vs read replica: what’s the difference?
3) What security group rule should exist between app and DB?
4) Name 2 operational tasks you still must think about even with RDS.

## Next

Next: [Lesson 17 — Load Balancers (ALB) Deep Dive](17-load-balancers-alb.md)
