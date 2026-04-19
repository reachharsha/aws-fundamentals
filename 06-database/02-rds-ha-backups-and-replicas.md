---
title: "06.02 - RDS HA, Backups, and Replicas"
render_with_liquid: false
---

# 06.02 — RDS: HA, Backups, and Replicas

This lesson turns “I can create an RDS instance” into “I can run an RDS database in production.”

## 1) High availability inside a region: Multi-AZ

**Multi-AZ** improves availability inside a region.

High-level behavior:

- RDS maintains a standby in another AZ
- failover happens when the primary has issues

What Multi-AZ is for:

- availability (reduce downtime)

What Multi-AZ is not mainly for:

- read scaling

Design implication:

- Multi-AZ is part of your “production baseline” for important systems.

## 2) Read scaling: read replicas

**Read replicas** are used to scale **reads**.

Use cases:

- reporting and analytics queries
- read-heavy traffic patterns
- reducing load on the primary

Trade-offs:

- replication lag (replica may be behind)
- more operational complexity

Common mistake:

- trying to use a read replica as a “hot standby” without understanding lag and failover behavior.

## 3) Backups: automated backups vs manual snapshots

Two key backup mechanisms:

- **Automated backups** (PITR)
- **Manual snapshots** (operator-controlled)

### Automated backups

Automated backups support **point-in-time restore (PITR)**.

This is your “recover from a bad deploy or accidental delete” feature.

### Manual snapshots

Manual snapshots are usually taken:

- before risky operations (major upgrades, schema changes)
- as part of change management

## 4) RPO and RTO (the decision makers)

Two recovery metrics drive architecture:

- **RPO (Recovery Point Objective)**: how much data loss is acceptable
- **RTO (Recovery Time Objective)**: how long downtime is acceptable

Example interpretation:

- If RPO is 5 minutes, you need a design where losing more than 5 minutes of data is unlikely.
- If RTO is 10 minutes, your restore/failover process must be fast enough.

## 5) Backups are useless until you test restores

Restore testing answers questions like:

- can we actually restore successfully?
- how long does restore take in our environment?
- do we know the steps when an incident happens?

Without restore testing, you don’t really know your RTO.

## 6) Monitoring and signals (what to alarm on)

Metrics you should watch:

- CPU
- free storage
- connections
- read/write latency

Events you should watch:

- failovers
- storage autoscaling events (if enabled)
- backup/snapshot success/failure

## 7) AcmeShop production baseline decisions

For AcmeShop, a sensible baseline is:

- Multi-AZ enabled (for important environments)
- automated backups enabled with defined retention
- alarms on storage, latency, and connections

Add read replicas only when:

- you have a measured read bottleneck
- you know which queries can tolerate replica lag

## 8) Common mistakes

- confusing read replica with Multi-AZ
- backups enabled but never restore-tested
- no alarms (you discover issues only after customers do)
- treating RPO/RTO as “later” rather than design inputs

## Summary

- Multi-AZ = availability
- Read replicas = read scaling
- Backups require defined RPO/RTO and restore testing

## Checkpoint questions

1) Multi-AZ vs read replica — explain the difference.
2) What is RPO and RTO?
3) Why is restore testing important?
4) Name 4 RDS metrics you would alarm on.
5) What does replication lag mean for application behavior?

## Hands-on (optional)

1) Choose RPO/RTO targets for AcmeShop and justify them.
2) Describe a restore test you would run monthly.
3) Decide whether AcmeShop needs a read replica and explain your reasoning.

## Next

Next: [07.01 — Load Balancers (ALB)](../07-traffic/01-load-balancer.md)
