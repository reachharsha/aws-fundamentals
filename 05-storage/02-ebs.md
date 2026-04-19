---
title: "05.02 - EBS (Elastic Block Store)"
render_with_liquid: false
---

# 05.02 — EBS (Elastic Block Store)

EBS is the “virtual disk” for EC2 instances. It behaves like block storage: you partition, format, mount, and read/write it like a hard drive.

## 1) What EBS is

**EBS (Elastic Block Store)** provides block storage volumes for EC2.

You typically use EBS for:

- instance root volumes (boot disks)
- attached data volumes

EBS volumes:

- attach to EC2 instances
- persist independently of the instance lifecycle
- can be backed up via snapshots

## 2) The key constraint: EBS is AZ-scoped

An EBS volume lives in **one Availability Zone**.

That means:

- you cannot directly attach it to an instance in a different AZ

This is why EBS is not a multi-AZ shared disk.

Design implication:

- “multi-AZ resilience” must be handled at a higher layer (ASG + stateless design, managed databases, replication, backups).

## 3) Block storage vs object storage (when to use which)

Use block storage (EBS) when you need:

- a filesystem
- low-latency random I/O
- OS disks or database-like storage on a server

Use object storage (S3) when you need:

- durable object storage
- massive scale
- lifecycle-based cost optimization

## 4) Snapshots (backup, clone, DR)

Snapshots are backups of EBS volumes.

Use cases:

- regular backups
- create new volumes from snapshots
- copy snapshots to another region (DR)

Practical production guidance:

- define snapshot frequency and retention
- test restores (backups you can’t restore are not backups)

## 5) Performance and sizing (what to watch)

EBS performance depends on volume type and configuration.

You should at least understand that:

- volume types differ (general purpose vs provisioned IOPS)
- performance can bottleneck application latency

Operational mindset:

- start with a reasonable default
- monitor I/O wait / disk metrics
- tune only if needed

## 6) Encryption (baseline expectation)

EBS supports encryption at rest.

In many orgs:

- encrypted volumes are the default

If you use customer-managed KMS keys, access control becomes part of your security model.

## 7) Where EBS fits in AcmeShop

In a typical AcmeShop architecture:

- app servers are replaceable (Auto Scaling)
- critical data lives in managed services (RDS, S3)

So EBS is mainly:

- OS/root disk
- temporary files/cache (if appropriate)

Avoid designing the app so it “depends” on one instance’s EBS volume for important state.

## 8) Troubleshooting EBS-related problems

Common symptoms:

- instance boots slowly
- high application latency
- high I/O wait
- disk full

Debug checklist:

- check instance and EBS CloudWatch metrics
- confirm volume size and performance configuration
- check OS-level disk usage and filesystem health

## 9) Common mistakes

- treating EBS as multi-AZ shared storage
- no snapshot/backup strategy
- storing critical state on ASG instances
- ignoring disk performance until production is slow

## Summary

- EBS is block storage attached to EC2
- It is AZ-scoped; snapshots are the backup + cloning mechanism
- In scalable architectures, keep important state outside the instance

## Checkpoint questions

1) What is block storage and how is it different from object storage?
2) Why does AZ-scoping matter for EBS?
3) What can you do with an EBS snapshot?
4) Why is storing critical state on ASG instances risky?
5) Name 3 symptoms of disk performance/storage problems.

## Hands-on (optional)

1) Define a snapshot policy for AcmeShop app server volumes (frequency + retention).
2) Explain where AcmeShop should store uploads vs product images and why.

## Next

Next: [06.01 — RDS (Managed Relational Databases)](../06-database/01-rds.md)
