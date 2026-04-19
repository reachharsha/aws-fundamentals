---
title: "AWS Fundamentals: 15 - EBS (Block Storage)"
render_with_liquid: false
---

# Lesson 15 — EBS (Elastic Block Store) Deep Dive

## 1) What it is

**EBS** provides block storage volumes (virtual disks) for EC2 instances.

Think of EBS as:

- a hard drive attached to a server

## 2) Why it’s needed

EC2 needs persistent storage for:

- operating system
- application binaries
- temporary working data

EBS is persistent across instance reboots.

## 3) Where it fits in AcmeShop

AcmeShop EC2 instances have:

- an EBS root volume

But critical data should live in:

- RDS (database)
- S3 (objects)

This keeps the app tier stateless and replaceable.

## 4) How it works (beginner → advanced)

### Beginner: AZ-scoped

An EBS volume is created in a specific **AZ**.

It can only be attached to an EC2 instance in the same AZ.

### Intermediate: volume types and performance

EBS has volume types with different performance characteristics.

Practical idea:

- choose based on IOPS and throughput needs

### Intermediate: resizing

You can often increase volume size without rebuilding everything (subject to filesystem steps).

### Advanced: snapshots

Snapshots are backups of EBS volumes.

Snapshots help with:

- backup
- migration
- creating new volumes

### Advanced: encryption

EBS supports encryption.

You should treat encryption as default for production.

## 5) Common mistakes beginners make

- Storing important application state on EBS when using Auto Scaling
- Forgetting EBS is AZ-scoped
- No snapshot/backup strategy

## 6) Interview explanation

"EBS provides persistent block storage volumes for EC2. Volumes are AZ-scoped and can be backed up using snapshots. For scalable architectures I avoid storing critical state on EBS for the app tier and instead use managed services like RDS and S3, treating instances as replaceable."

## Summary

- EBS is the disk for EC2
- AZ-scoped, snapshot-backed
- Don’t store critical state on app-server disks

## Checkpoint questions

1) Why is EBS considered AZ-scoped?
2) What is an EBS snapshot used for?
3) Why is storing state on EC2/EBS risky with Auto Scaling?
4) Where should AcmeShop store critical state instead?

## Next

Next: [Lesson 16 — RDS (Managed Relational Database) Deep Dive](16-rds.md)
