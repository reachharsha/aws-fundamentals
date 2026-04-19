---
title: "02.03 - Route Tables"
render_with_liquid: false
---

# 02.03 — Route Tables (Routing Logic)

Route tables are the “routing brain” of your VPC. Most networking confusion goes away once you understand that **public vs private** is mostly about **routes**.

## 1) What a route table is

A **route table** is a set of rules that tells a subnet:

- for destination X, send traffic to target Y

Each route is:

- destination CIDR → target

Example:

- `0.0.0.0/0` → IGW (send all non-local IPv4 traffic to the internet gateway)

## 2) Core rules you must know

- Every subnet is associated with **one** route table.
- Every VPC has a **main** route table.
- Every route table includes a **local** route for the VPC CIDR.

### The local route

The local route enables traffic within the VPC.

This is why your app instances can reach your DB subnets at the routing layer.

Then security groups decide if it’s allowed.

## 3) Common route targets (memorize the names)

In real AWS designs you’ll see route targets like:

- **local** (VPC internal)
- **IGW** (internet gateway)
- **NAT gateway** (private subnet outbound to internet)
- **VPC endpoint** (gateway endpoint like S3)
- **VPC peering connection** (VPC-to-VPC)
- **Transit Gateway** (hub routing)
- **Virtual private gateway (VGW)** (site-to-site VPN / Direct Connect)
- **Network interface / instance** (advanced patterns, e.g., NAT instance)

You don’t need to implement all, but you should recognize them.

## 4) Route selection: longest prefix match (advanced but important)

If multiple routes match a destination, the most specific route wins.

Example:

- `10.0.1.0/24` is more specific than `10.0.0.0/16`

This matters for:

- VPC endpoints
- peering
- transit gateway designs

## 5) AcmeShop route table design

### Public route table

- `10.0.0.0/16` → local
- `0.0.0.0/0` → IGW

Used by:

- ALB subnets
- NAT subnets

### Private app route table

- `10.0.0.0/16` → local
- `0.0.0.0/0` → NAT

Used by:

- EC2/ASG or EKS worker subnets

### Private DB route table (isolated)

- `10.0.0.0/16` → local

No default route to IGW or NAT.

Used by:

- RDS subnets

## 6) Debugging route table problems (fast checklist)

When “it should be reachable but isn’t,” check:

1) Is the subnet associated with the expected route table?
2) Is there a route to the destination?
3) Is the target in the right state (IGW attached, NAT exists, etc.)?
4) Are security groups/NACLs allowing the traffic?

Common example:

- You created an IGW but forgot to add the IGW route to the public route table.

## 7) Common mistakes

- Adding an IGW route to private subnets
- Accidentally using the main route table for everything
- Debugging security groups when the issue is missing routes

## Summary

- Route tables decide where subnet traffic goes
- The local route enables internal VPC connectivity
- Public/private behavior is created by route tables + gateways

## Checkpoint questions

1) What does a route table control (subnet or instance)?
2) What is the local route and why can’t you remove it?
3) Which route makes a subnet public?
4) What does “longest prefix match” mean in routing?
5) Why should DB subnets usually have no default route to IGW/NAT?

## Hands-on (optional)

1) Write the exact routes you expect in public, private-app, and private-db route tables.
2) Explain what breaks if you attach the private app subnets to the public route table.

## Next

Next: [02.04 — Internet Gateway](04-internet-gateway.md)
