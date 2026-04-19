---
title: "07.04 - Private DNS and Route 53 Resolver"
render_with_liquid: false
---

# 07.04 — Private DNS and Route 53 Resolver (Inside the VPC)

Public DNS is only half the story.

Real-world AWS architectures need internal names like:

- `db.internal.acmeshop.com`
- `orders.internal.acmeshop.com`

Those names must resolve *inside* a VPC, often without any internet path.

## 1) What “private DNS” means

Private DNS means:

- names resolve only for clients inside your private network (VPC)
- answers can point to private IPs or internal AWS endpoints

This is a core building block for:

- tier separation
- service-to-service communication
- hybrid connectivity (on-prem ↔ AWS)

## 2) The VPC DNS resolver (AmazonProvidedDNS)

Every VPC has a built-in DNS resolver (commonly called AmazonProvidedDNS).

Practical outcomes:

- EC2 instances can resolve AWS DNS names
- private hosted zones can be resolved inside the VPC

VPC settings that matter:

- enable DNS resolution
- enable DNS hostnames

If these are off, many “random” things break.

## 3) Private hosted zones

A **private hosted zone** is a Route 53 hosted zone that answers queries only for associated VPCs.

Use cases:

- `internal.acmeshop.com`
- service discovery for private services

Key behaviors:

- public internet resolvers cannot query it
- only VPCs you associate can resolve it

### Split-horizon DNS

You can use the same domain publicly and privately with different answers.

Example:

- Public `acmeshop.com`:
  - `www.acmeshop.com` → public ALB
- Private `acmeshop.com` (or `internal.acmeshop.com`):
  - `db.internal.acmeshop.com` → private endpoint

This pattern is powerful but must be carefully managed to avoid confusion.

## 4) Hybrid DNS (advanced but common)

If you connect on-prem to AWS (VPN/Direct Connect), you often need:

- on-prem clients to resolve AWS private names
- AWS clients to resolve on-prem internal names

This is where Route 53 Resolver endpoints and forwarding rules come in.

High-level idea:

- **inbound resolver endpoint**: on-prem can query into AWS
- **outbound resolver endpoint**: AWS can forward queries to on-prem DNS

You don’t need to implement this in beginner labs, but you must understand the concept.

## 5) Troubleshooting private DNS

Symptoms and likely causes:

- "name resolves publicly but not inside VPC":
  - private zone not associated with that VPC
  - VPC DNS resolution disabled

- "name resolves inside VPC but not on laptop":
  - it’s a private zone (expected)

- "wrong answer inside VPC":
  - split-horizon zone conflict
  - record exists in both public and private zones

## 6) AcmeShop: recommended private DNS naming

Simple and clear pattern:

- Public:
  - `www.acmeshop.com`
  - `api.acmeshop.com`

- Private:
  - `db.internal.acmeshop.com`
  - `cache.internal.acmeshop.com`

This makes it obvious which names are reachable from where.

## Summary

- Private DNS is essential for secure internal architectures
- Private hosted zones serve DNS only inside associated VPCs
- Route 53 Resolver supports hybrid DNS patterns via endpoints

## Checkpoint questions

1) What is a private hosted zone and who can resolve it?
2) What is split-horizon DNS and why can it be confusing?
3) Name 2 VPC DNS settings that can break name resolution if disabled.
4) In a hybrid setup, what’s the purpose of resolver inbound vs outbound endpoints?

## Next

Next: [08.01 — CloudWatch (Metrics, Logs, Alarms)](../08-observability/01-cloudwatch.md)