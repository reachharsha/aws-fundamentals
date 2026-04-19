---
title: "AWS Fundamentals: 05 - Route Tables"
render_with_liquid: false
---

# Lesson 05 — Route Tables (How Routing Works)

## 1) What it is

A **route table** tells a subnet where to send network traffic.

It is a set of rules like:

- destination CIDR → target

Example:

- `0.0.0.0/0` → Internet Gateway

## 2) Why it’s needed

Without routing rules:

- your subnets can’t reach the internet
- your private subnets can’t use NAT
- your network tiers can’t behave differently

Route tables are what make “public” and “private” behavior real.

## 3) Where it fits in AcmeShop

We use different route tables:

- Public route table (public subnets):
  - `0.0.0.0/0` → IGW
- Private app route table (app subnets):
  - `0.0.0.0/0` → NAT Gateway
- Private DB route table (db subnets):
  - no default internet route

## 4) How routing works (beginner → advanced)

### Beginner: every subnet must be associated

Each subnet is associated with exactly one route table at a time.

### Intermediate: the “local” route exists automatically

Every route table has an automatic **local** route that lets subnets talk within the VPC CIDR.

This is why app servers can reach the database (routing-wise) before security controls are applied.

### Advanced: route matching uses the most specific route

When multiple routes could match, networking uses **longest prefix match**.

Meaning:

- a route for `10.0.1.0/24` is more specific than `10.0.0.0/16`

This matters in complex networks.

## 5) Advanced routing concepts you should know

You will hear these terms in real jobs:

- **Route propagation** (routes learned from VPN/Transit connections)
- **VPC endpoints** (routes to AWS services privately)
- **VPC peering / Transit Gateway** (routes to other networks)

You don’t need all of them today, but route tables are where routing decisions live.

## 6) Common mistakes beginners make

- Forgetting to associate the correct route table to the subnet
- Adding IGW routes to private subnets
- Debugging security groups when the real issue is routing (or the opposite)

## 7) Interview explanation

"Route tables control routing per subnet. I use a public route table that routes 0.0.0.0/0 to the IGW for internet-facing subnets, and private route tables that route 0.0.0.0/0 to NAT for outbound-only access. Routing is separate from security controls like security groups and NACLs."

## Summary

- Route tables define subnet traffic paths
- Public vs private behavior is created by route tables
- Routing and security are different layers

## Checkpoint questions

1) What is the job of a route table?
2) Which route usually makes a subnet “public”?
3) Why do private subnets route to NAT instead of IGW?
4) What does “longest prefix match” mean in routing?

## Next

Next: [Lesson 06 — Internet Gateway (Public Internet Access)](06-internet-gateway.md)
