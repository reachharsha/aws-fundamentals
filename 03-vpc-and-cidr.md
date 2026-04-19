---
title: "AWS Fundamentals: 03 - VPC + CIDR"
render_with_liquid: false
---

# Lesson 03 — VPC + CIDR (IP Planning)

## 1) What it is

**VPC (Virtual Private Cloud)** is your private network in AWS.

Inside a VPC you create:

- subnets
- route tables
- gateways
- security controls

**CIDR** is the IP address range for your VPC or subnet.

Example: `10.0.0.0/16`

## 2) Why it’s needed

You need a controlled network to:

- isolate your application
- design public vs private tiers
- control routing and access

CIDR planning prevents painful problems later (overlaps, running out of IPs).

## 3) Where it fits in AcmeShop

AcmeShop lives inside one VPC.

That VPC contains:

- public subnets for ALB and NAT
- private app subnets for EC2/EKS
- private DB subnets for RDS

## 4) CIDR from beginner → advanced

### Beginner: what “/16” means

`10.0.0.0/16` means:

- the first 16 bits are the network
- the remaining bits are host addresses

Practical shortcut:

- smaller “/number” = bigger network
- bigger “/number” = smaller network

Common sizes:

- `/16` (big)
- `/20` (medium)
- `/24` (small)

### Intermediate: you need room for growth

If you pick too small a CIDR, you can run out of IPs in subnets.

If you pick too large, it’s not “bad”, but you should still be organized.

### Advanced: avoid overlap (future networking)

If you ever connect your VPC to:

- another VPC (peering/transit)
- on-prem network (VPN/Direct Connect)

then overlapping CIDRs become a major problem.

So choose CIDRs that don’t conflict with likely future networks.

## 5) VPC design essentials

### Default VPC vs custom VPC

- Default VPC exists automatically in many accounts
- For real production architecture, create a **custom VPC** so you control everything

### Multi-AZ design starts here

Even inside one VPC, you spread across 2+ AZs:

- Subnet A in AZ-1
- Subnet B in AZ-2

## 6) Advanced VPC topics you should know exist

You don’t need to implement these on day one, but you must understand the words:

- **Secondary CIDR blocks** (expand VPC addressing)
- **IPv6** in a VPC
- **VPC Endpoints** (private access to AWS services without NAT)
- **VPC Peering / Transit Gateway** (connect networks)

We will touch these when relevant.

## 7) Common mistakes beginners make

- Picking CIDRs randomly without thinking about future connections
- Creating everything in one subnet (no tiering)
- Using the default VPC without understanding it

## 8) Interview explanation

"A VPC is an isolated network in AWS. I plan the VPC CIDR to avoid overlaps with future networks and to provide enough IP space for multiple subnets across multiple AZs. Then I split the VPC into public and private subnets with controlled routing and layered security."

## Summary

- VPC = your AWS network boundary
- CIDR planning prevents long-term pain
- Design multi-AZ from the beginning

## Checkpoint questions

1) What is a VPC in one sentence?
2) Why does CIDR overlap matter in the real world?
3) Why do we design subnets across multiple AZs?
4) Name 2 advanced VPC topics you should know exist.

## Next

Next: [Lesson 04 — Subnets (Public vs Private)](04-subnets-public-private.md)
