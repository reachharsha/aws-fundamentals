---
title: "01.02 - Regions and Availability Zones"
render_with_liquid: false
---

# 01.02 — Regions and Availability Zones (AZs)

## 1) Region vs Availability Zone (AZ)

### Region

A **Region** is a geographic area (example: Mumbai, Frankfurt, Sydney).

You choose a region based on:

- latency to users
- compliance/data residency
- service availability
- cost

### Availability Zone (AZ)

An **AZ** is an isolated failure domain inside a region.

Key idea:

- AZs exist so you can survive common datacenter-level failures without leaving the region.

## 2) Why regions and AZs matter (production availability)

Failures happen:

- individual servers fail (common)
- entire AZs can have problems (less common but real)

If your system runs in only one AZ:

- one AZ issue can cause a full outage

If your system runs across multiple AZs:

- the system can keep serving traffic during many failures

Multi-AZ is the baseline for availability.

## 3) Scope: global vs regional vs AZ-scoped

Not everything “lives” in the same scope.

High-level examples:

- **Global**: IAM (identity), Route 53 (DNS)
- **Regional**: VPC, EC2, RDS, ALB
- **AZ-scoped**: EBS volumes

Practical beginner rule:

- if something disappears in the console, check the region selector.

## 4) Multi-AZ in AcmeShop (how services map)

AcmeShop baseline across 2 AZs:

- ALB deployed across two public subnets (two AZs)
- app tier across two private subnets (two AZs)
- DB uses Multi-AZ when availability is required

Important gotchas:

- EBS volumes are AZ-scoped (a disk in AZ-A doesn’t attach in AZ-B)
- NAT gateways are AZ-specific (designing for AZ failures requires careful placement)

## 5) Multi-region vs multi-AZ

- **multi-AZ**: resilience inside one region (baseline)
- **multi-region**: disaster recovery / global design (advanced)

Multi-region is driven by requirements (RPO/RTO, regulatory, global latency). Don’t start there unless you need it.

## 6) Edge locations and Local Zones (awareness)

You may hear:

- edge locations (CDN/DNS/edge security)
- Local Zones (extend regions closer to some cities)

Learn multi-AZ first; these are later topics.

## 7) Common beginner mistakes

- running everything in one AZ but calling it “highly available”
- spreading app servers across AZs but leaving a single point of failure elsewhere
- creating resources in the wrong region

## Summary

- regions are geographic; AZs are isolated failure domains
- multi-AZ is the baseline for availability
- understand scope: global vs regional vs AZ-scoped

## Checkpoint questions

1) Region vs AZ: explain the difference.
2) Why is multi-AZ important for production?
3) Give one example of a global service and one AZ-scoped resource.
4) In AcmeShop, which tiers should be multi-AZ and why?
5) Name 2 single points of failure that can exist even in multi-AZ.

## Hands-on (optional)

1) Choose a region for AcmeShop and justify it.
2) Explain why EBS being AZ-scoped changes failover design.

## Next

Next: [01.03 — AWS Accounts and Access](03-aws-accounts-and-access.md)
