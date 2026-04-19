---
title: "02.01 - VPC (Virtual Private Cloud)"
render_with_liquid: false
---

# 02.01 — VPC (Virtual Private Cloud)

VPC networking is the foundation of almost everything you do in AWS. If VPC fundamentals are unclear, services like ALB, EC2, RDS, and EKS will feel confusing because you won’t know how traffic is supposed to flow.

## 1) What a VPC is (clear definition)

A **VPC (Virtual Private Cloud)** is a logically isolated virtual network inside AWS.

Inside a VPC you control:

- the IP address range (CIDR)
- how the network is split into subnets
- how subnets route traffic (route tables)
- how the VPC connects to the outside world (IGW, NAT)
- how the VPC privately reaches AWS services (VPC endpoints)
- the network security layers (security groups, NACLs)

## 2) Scope: VPC is regional, subnets are AZ-scoped

Important scope rules:

- A **VPC** is a **regional** resource.
- A **subnet** is **in one Availability Zone**.

This is why production designs create subnets across multiple AZs.

## 3) The building blocks of a VPC (what to learn first)

Think of the VPC like a set of “network knobs”:

- **CIDR**: your IP space
- **Subnets**: where things live
- **Route tables**: where traffic goes
- **Internet Gateway (IGW)**: internet connectivity for public subnets
- **NAT Gateway**: outbound internet for private subnets (IPv4)
- **VPC endpoints**: private connectivity to AWS services
- **Security groups**: stateful firewall on resources
- **NACLs**: stateless firewall on subnets
- **VPC DNS settings**: enables name resolution inside the VPC

Beginner tip:

- routing decides *where traffic can go*
- security decides *whether traffic is allowed*

## 4) AcmeShop VPC blueprint

We use a standard 3-tier baseline:

```
Internet
	|
  IGW
	|
Public Subnets (2 AZs): ALB + NAT
	|
Private App Subnets (2 AZs): EC2/ASG or EKS
	|
Private DB Subnets (2 AZs): RDS
```

Key principles:

- Only the ALB is internet-facing.
- The app tier is private but can still reach the internet outbound via NAT.
- The database tier is isolated (no direct internet route).

## 5) CIDR planning (beginner → advanced)

### Beginner: what CIDR means

CIDR defines the size of your VPC.

Example: `10.0.0.0/16`

Quick intuition:

- smaller `/number` → larger network
- larger `/number` → smaller network

### Intermediate: plan for scaling (and for managed services)

If you choose a small CIDR, you can run out of IPs quickly.

Why this happens:

- AWS reserves IPs in each subnet
- modern platforms (like Kubernetes/EKS) consume many IPs

The exact subnet sizes depend on the architecture, but the key is:

- choose a CIDR that leaves room for more subnets and more workloads

### Advanced: avoid overlapping CIDRs

Overlapping CIDRs become painful when you connect networks:

- VPC peering
- Transit Gateway
- VPN / Direct Connect to on-prem

If you ever plan to connect AcmeShop VPC to anything else, avoid CIDR overlap.

Practical guideline:

- pick a consistent private range strategy across accounts/environments

## 6) VPC DNS (often overlooked)

Inside a VPC, AWS provides DNS resolution.

If VPC DNS resolution/hostnames are disabled, you can see weird symptoms like:

- instances can’t resolve AWS service endpoints
- private hosted zones don’t work as expected

You don’t need to memorize every switch now, but remember:

- VPC DNS settings can break things in surprising ways.

## 7) Connectivity beyond one VPC (advanced awareness)

As systems grow, you’ll connect networks:

- **VPC peering**: simple VPC-to-VPC connectivity
- **Transit Gateway (TGW)**: hub-and-spoke network connectivity at scale
- **VPN / Direct Connect**: connect to on-prem

This is why early CIDR planning matters.

## 8) Observability: VPC Flow Logs

**VPC Flow Logs** help you see:

- which traffic is accepted/rejected
- what’s talking to what

When debugging network issues, flow logs are often faster than guessing.

## 9) Troubleshooting checklist (the fastest way to debug)

When something “can’t connect,” check in this order:

1) **Route table**: is there a route to the destination?
2) **Security group**: is inbound/outbound allowed?
3) **NACL**: is traffic blocked at subnet level?
4) **IGW/NAT/endpoints**: is the right gateway in place?
5) **DNS**: are names resolving to what you think?

## 10) Common beginner mistakes

- Using the default VPC without understanding what it created for you
- Putting all tiers in one subnet
- Thinking “private subnet” automatically means “secure”
- Random CIDR selection that blocks future connectivity

## Summary

- VPC is your network boundary in AWS
- Routing + security layering is how AWS networks are designed
- CIDR planning and multi-AZ subnets are foundational

## Checkpoint questions

1) VPC vs subnet: which is regional and which is AZ-scoped?
2) In what order do you debug a connectivity issue (routing vs security)?
3) Why does CIDR overlap matter for future network connectivity?
4) In AcmeShop, which tiers should be public vs private and why?
5) What are VPC Flow Logs used for?

## Hands-on (optional)

1) Pick a CIDR for AcmeShop and write your subnet plan for 2 AZs (public/app/db).
2) Draw the traffic path from internet → ALB → app → DB, including which gateways/routes are involved.

## Next

Next: [02.02 — Subnets (Public vs Private)](02-subnets.md)
