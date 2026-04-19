---
title: "07.03 - Route 53 Routing Policies"
render_with_liquid: false
---

# 07.03 — Route 53 Routing Policies (Deep Dive)

Routing policies are Route 53’s way of choosing which answers to return for a name. This enables rollout strategies, regional designs, and failover — but remember the DNS truth:

- Route 53 answers queries.
- Clients/resolvers cache answers.
- DNS is not an L7 traffic manager like an ALB.

## 1) The first rule: DNS routing is not load balancing

DNS “routing”:

- returns one or more endpoints

It does not guarantee:

- perfect traffic distribution
- instant failover
- per-request decisions

Because resolvers cache results for TTL.

## 2) Why routing policies exist

You may want:

- **blue/green** or **canary** releases
- **multi-region** designs (latency or DR)
- **active-passive failover**
- geo-based routing

Route 53 policies provide building blocks for these.

## 3) The main routing policies (what they do, when to use)

### Simple

- one record set

Use when:

- you have one endpoint (one ALB)

### Weighted

Returns answers based on weights.

Use for:

- canary deployments (example: 95/5)
- gradual migrations

Reality check:

- distribution is approximate because caching affects who sees which answer

### Failover

Primary/secondary based on health.

Use for:

- active-passive DR patterns

Important:

- health checks + TTL define how quickly users stop getting the primary answer

### Latency-based

Routes users to the region that should offer lowest latency.

Use for:

- active-active multi-region applications

Note:

- DNS latency routing does not measure your full application latency; it’s a routing heuristic.

### Geolocation

Routes based on where the user is.

Use for:

- compliance constraints
- region-specific experiences

### Multi-value answer

Returns multiple healthy values.

Use when:

- you want DNS to return multiple IPs and let clients choose

But:

- it is not a replacement for an ALB

## 4) Health checks (how failover really works)

Route 53 can check endpoint health and influence answers.

Key operational reality:

- health checks detect failure
- resolvers cache answers
- users move over when caches refresh

So:

- failover is “fast-ish”, not instant

## 5) AcmeShop scenarios (real architecture patterns)

### Scenario A: Canary deployment

Goal:

- send a small % of users to the new version

Pattern:

- weighted routing for `www.acmeshop.com`
- old ALB weight 95
- new ALB weight 5

Increase gradually if metrics are good.

### Scenario B: Disaster recovery (active-passive)

Goal:

- use Region B only when Region A fails

Pattern:

- failover routing
- primary: ALB in Region A
- secondary: ALB in Region B

Dependencies:

- data strategy (replication and RPO/RTO)
- tested runbooks

### Scenario C: Multi-region (active-active)

Goal:

- route users to the closest healthy region

Pattern:

- latency-based routing to ALBs in multiple regions

Then you still need:

- consistent deployment
- global data strategy or region-local data design

## 6) TTL strategy (advanced practical)

TTL is not just “performance.” It’s an operational knob.

- high TTL: fewer DNS queries, slower change/failover
- low TTL: faster change/failover, more DNS queries

Operational pattern:

- lower TTL ahead of planned migrations
- raise TTL back after stability is confirmed

## 7) Common mistakes

- assuming DNS gives per-request traffic management
- using failover policy without health checks and realistic TTL
- making routing policies complex without monitoring

## Summary

- Routing policies control which DNS answers Route 53 returns
- TTL + caching define how quickly users observe changes
- Use ALB for load balancing; use Route 53 for routing and strategy

## Checkpoint questions

1) Why is Route 53 “routing” not the same as ALB load balancing?
2) Weighted routing: what problem does it solve and what limitation does caching create?
3) Failover routing: what are the two most important factors that affect failover speed?
4) Give one AcmeShop use case for latency-based routing.
5) When would multi-value answer routing be useful, and why doesn’t it replace ALB?

## Next

Next: [07.04 — Private DNS and Route 53 Resolver](04-private-dns-and-route53-resolver.md)

