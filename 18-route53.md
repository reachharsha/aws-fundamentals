---
title: "AWS Fundamentals: 18 - Route 53 (DNS)"
render_with_liquid: false
---

# Lesson 18 — Route 53 (DNS) Deep Dive

## 1) What it is

**Route 53** is AWS’s DNS service.

DNS (Domain Name System) converts names into targets.

Example:

- `www.acmeshop.com` → ALB DNS name

## 2) Why it’s needed

Humans use names; infrastructure changes.

DNS gives you:

- a stable entry point
- control over routing behavior
- support for failover patterns

## 3) Where it fits in AcmeShop

It is the start of the user path:

User → Route 53 → ALB → App → RDS

## 4) DNS basics (beginner)

Important terms:

- **Domain**: `acmeshop.com`
- **Record**: mapping like `www` → target
- **TTL**: how long resolvers cache the record

## 5) Route 53 concepts (intermediate → advanced)

### Hosted zones

- Public hosted zone: internet DNS
- Private hosted zone: DNS inside a VPC

### Record types you must recognize

- A / AAAA (IPv4/IPv6)
- CNAME (alias to another name)

### Alias records (important in AWS)

Route 53 supports **alias records** that can point to AWS resources like ALB.

Conceptually:

- you map your domain to the ALB without hardcoding IPs

### Routing policies (advanced practical)

Route 53 supports routing strategies such as:

- simple (normal)
- weighted (split traffic between versions)
- latency-based (send users to lowest latency region)
- failover (primary/secondary)
- geolocation (based on user location)
- multi-value answer (returns multiple healthy records)

You won’t use all of these on day one, but you should know they exist.

### Health checks

Route 53 can perform health checks and support failover routing.

This enables DNS-level resilience patterns.

## 6) Common mistakes beginners make

- Confusing DNS routing with load balancing (DNS points; ALB balances)
- Ignoring TTL and expecting instant cutover
- Using CNAME at zone apex when an alias is the right tool

## 7) Interview explanation

"Route 53 provides DNS. I use it to map the application domain to the ALB using alias records, giving a stable entry point while the infrastructure scales and changes. Route 53 also supports routing policies like weighted and failover and can integrate with health checks for resilience."

## Summary

- Route 53 is DNS and routing logic for domains
- Alias records connect domains to AWS resources like ALB
- TTL and routing policies matter in production

## Checkpoint questions

1) What is DNS and why do we need it?
2) Why do we point `www.acmeshop.com` to an ALB instead of directly to an EC2 instance?
3) What does TTL do?
4) Name 2 Route 53 routing policies and why you’d use them.

## Next

Next: [Lesson 19 — CloudWatch (Metrics, Logs, Alarms) Deep Dive](19-cloudwatch.md)
