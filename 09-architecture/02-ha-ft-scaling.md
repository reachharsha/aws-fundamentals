---
title: "09.02 - HA, Fault Tolerance, and Scaling"
render_with_liquid: false
---

# 09.02 — High Availability, Fault Tolerance, and Scaling

This is the mindset that separates “I can deploy” from “I can operate.”

## 1) High availability (HA)

**High availability** means the system stays available even when components fail.

In AWS, HA usually starts with:

- multi-AZ design
- load balancing
- automated health checks and replacement

HA is about:

- reducing downtime from common failures

## 2) Fault tolerance (FT)

**Fault tolerance** is stronger than HA.

The system continues operating with minimal impact during failures because:

- redundancy exists at every critical layer
- the system is designed to degrade gracefully

FT usually requires:

- redundancy + automation
- careful dependency design (timeouts, retries, backoff)

## 3) Scaling (it’s not just adding servers)

Two scaling types:

- **vertical scaling**: bigger instance
- **horizontal scaling**: more instances

Cloud architectures prefer horizontal scaling, but it requires:

- a stateless app tier
- externalized state (DB/cache/object storage)

Scaling is a whole-system problem:

- if app tier scales but DB doesn’t, you still fail under load

## 4) Bottlenecks and backpressure (production mindset)

Common bottlenecks:

- database (CPU, storage, locks)
- external APIs
- network constraints
- inefficient queries

Good systems apply backpressure:

- queues
- rate limits
- circuit breakers

Even if you don’t implement these today, you should know the patterns.

## 5) DR vocabulary (RPO/RTO) and strategies

Two recovery metrics drive architecture:

- **RPO**: maximum acceptable data loss
- **RTO**: maximum acceptable downtime

Multi-AZ helps HA inside a region.

Multi-region designs support DR when an entire region is impacted.

High-level DR strategy spectrum (from simplest to strongest):

- backup and restore
- warm standby
- multi-site active/active

## 6) AcmeShop: practical HA baseline

Baseline production-style choices:

- ALB across 2 AZs
- ASG across 2 AZs
- RDS Multi-AZ
- backups + restore tests
- CloudWatch alarms + CloudTrail auditing

This baseline handles many common failures without human intervention.

## 7) Failure thinking (practice scenarios)

Be able to answer:

- what happens when one instance dies?
- what happens when one AZ is impaired?
- how long does DB failover take and what does the app experience?
- what happens if NAT is down (can instances still reach required dependencies?)

## Summary

- HA: multi-AZ redundancy + automated recovery
- FT: deeper resilience with minimal impact (graceful degradation)
- Scaling: stateless tiers + measure bottlenecks
- DR: design based on RPO/RTO

## Checkpoint questions

1) HA vs FT — what’s the difference?
2) Why is stateless design important for horizontal scaling?
3) What are RPO and RTO?
4) Name 4 scaling bottlenecks other than CPU.
5) Why are timeouts and retries part of resilience design?

## Hands-on (optional)

1) Choose RPO/RTO targets for AcmeShop and propose a DR strategy.
2) List 5 failure scenarios and describe what the system does for each.
