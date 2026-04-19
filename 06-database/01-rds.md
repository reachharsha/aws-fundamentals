---
title: "06.01 - RDS (Relational Database Service)"
render_with_liquid: false
---

# 06.01 — RDS (Relational Database Service)

## 1) What RDS is

**RDS (Relational Database Service)** is AWS’s managed relational database offering.

It supports engines such as:

- MySQL
- PostgreSQL
- MariaDB
- SQL Server

RDS manages a lot of the undifferentiated infrastructure work, but it does not make databases “set and forget.”

## 2) What “managed” really means (and what it doesn’t)

AWS typically handles:

- provisioning the underlying DB host
- automated backups (if enabled)
- patching/maintenance (within maintenance windows)
- host replacement on failure (depending on configuration)

You still own:

- schema design
- indexes and query performance
- connection management
- security controls (users, passwords, least privilege)
- capacity planning and monitoring

In other words:

- RDS reduces infrastructure toil, not database engineering.

## 3) Where RDS fits in AcmeShop

AcmeShop stores relational data such as:

- users
- orders
- products

Placement (baseline production pattern):

- RDS in **private DB subnets**
- security group allows inbound **only** from the app tier

This is the database equivalent of “no public IPs on servers.”

## 4) Core RDS building blocks

### DB instance

An RDS DB instance is the managed database host.

Key choices:

- engine and version
- instance size
- storage configuration

### DB subnet group

Defines which subnets RDS can use.

Best practice:

- private subnets
- across at least 2 AZs (even before you enable Multi-AZ)

### Security group

RDS is protected by a security group.

Baseline rule:

- allow the DB port inbound only from the App SG

### Backups (baseline requirement)

RDS supports automated backups.

You must decide:

- retention period
- backup window

And most importantly:

- whether you can restore (you must test it)

## 5) Scaling RDS (how it happens in reality)

RDS scaling is usually a mix of:

- **vertical scaling**: change instance size (more CPU/RAM)
- **storage scaling**: increase storage
- **read scaling**: add read replicas (covered in next lesson)

Design reality:

- databases often become the bottleneck first
- you need to know what kind of scaling you’re doing (read vs write)

## 6) Security for RDS (the practical checklist)

### Network isolation

- private subnets
- restrictive SG inbound rules

### Authentication and secrets

- create least-privilege DB users (don’t use admin everywhere)
- rotate credentials (Secrets Manager is a common pattern)

### Encryption

- enable encryption at rest (common baseline)
- use TLS in transit where possible

## 7) Observability: what to monitor

Even for a managed DB, you must watch:

- CPU and memory pressure
- connection count
- read/write latency
- free storage

Also plan for:

- slow queries (enable engine logs / performance tools)

## 8) Troubleshooting common RDS problems

Common failure modes:

- **timeout** connecting: SG/NACL/route/subnet issue
- **authentication failed**: wrong credentials/user privileges
- **too many connections**: app connection pool misconfigured
- **slow queries**: missing indexes, inefficient queries, lock contention
- **storage full**: writes fail, app breaks

Debug mindset:

- separate “network can’t reach DB” from “DB is reachable but unhealthy/slow.”

## 9) Common mistakes

- putting the DB in public subnets
- opening DB SG to the internet
- single-AZ DB for critical production data
- backups enabled but never restore-tested
- no alarms on storage/latency/connections

## Summary

- RDS is a managed relational database service
- Keep it private and allow inbound only from the app tier
- Backups, monitoring, and performance are still your responsibility

## Checkpoint questions

1) What does “managed” mean for RDS, and what do you still own?
2) Where should RDS live in a typical 3-tier VPC?
3) What should be the only inbound source to RDS?
4) Name 5 metrics/signals you would monitor.
5) What’s the difference between a network timeout and an auth failure?

## Hands-on (optional)

1) Draw the security group relationship: ALB SG → App SG → DB SG.
2) Define a minimal backup strategy (retention + restore test frequency).
3) List 3 “early warning” alarms you would configure for AcmeShop’s DB.

## Next

Next: [06.02 — RDS: HA, Backups, and Replicas](02-rds-ha-backups-and-replicas.md)
