---
title: "02.02 - Subnets (Public vs Private)"
render_with_liquid: false
---

# 02.02 — Subnets (Public vs Private)

Subnets are where your workloads live. If you understand subnets well, designing public/private tiers becomes straightforward.

## 1) What a subnet is

A **subnet** is a smaller IP range inside a VPC.

Two facts you must remember:

- A subnet belongs to **one Availability Zone**.
- A subnet is associated with:
	- a **route table** (routing)
	- a **network ACL** (subnet firewall)

## 2) Why subnets exist

Subnets allow you to:

- separate tiers (public entry, private app, isolated DB)
- apply routing rules per tier
- spread workloads across AZs for high availability

In production, “one big subnet” is almost never the right answer.

## 3) Public vs private (the correct definition)

This is the #1 subnet confusion.

### Public subnet

A subnet is considered **public** when:

- its route table has `0.0.0.0/0 → Internet Gateway (IGW)`

### Private subnet

A subnet is considered **private** when:

- it does not have a direct route to the IGW

Important clarifications:

- public/private is mainly about **routing**
- inbound internet access also requires public IPs and security rules

So:

- a “public subnet” does not automatically make an instance reachable from the internet

## 4) IP addressing details (the part that bites you later)

### AWS reserves IPs in every subnet

AWS reserves 5 IPs in each IPv4 subnet.

This reduces usable capacity, especially for small subnets.

### Subnet size impacts scaling

If you run:

- many EC2 instances
- or Kubernetes pods (EKS)

you may consume IPs faster than expected.

Practical implication:

- subnet sizing is a scaling decision, not just a “checkbox”

## 5) Public IPs, auto-assign, and “why can’t I SSH?”

Even if a subnet is public:

- an EC2 instance still needs a **public IPv4** (or EIP) to be reachable from the internet (for IPv4)

Many people get confused because:

- the subnet can have “auto-assign public IPv4” enabled/disabled
- instances can override this

In real architectures, avoid “SSH from the internet” anyway.

## 6) AcmeShop subnet layout (production-style)

Minimum baseline (2 AZs):

- Public subnet A: ALB + NAT
- Public subnet B: ALB + NAT
- Private app subnet A: EC2/ASG or EKS
- Private app subnet B: EC2/ASG or EKS
- Private DB subnet A: RDS
- Private DB subnet B: RDS

Sometimes you add dedicated subnets for:

- interface endpoints
- internal load balancers

But don’t overcomplicate early.

## 7) Subnet types you should recognize

- **Public subnet**: routes to IGW
- **Private subnet (with NAT)**: routes `0.0.0.0/0` to NAT for outbound
- **Isolated subnet**: no default route to IGW/NAT (common for DB)

## 8) Common mistakes

- Putting the database in a public subnet
- Creating everything in one subnet “because it works”
- Creating subnets only in one AZ (no HA)
- Using very small subnets, then running out of IPs
- Thinking “private subnet” alone means “secure”

## Summary

- Subnets are AZ-scoped slices of your VPC
- Public/private is defined primarily by route tables
- Good architectures use multiple subnets across multiple AZs

## Checkpoint questions

1) Why is a subnet tied to one AZ?
2) What exactly makes a subnet public?
3) What additional requirements are needed for inbound internet access (beyond a public subnet)?
4) Why can small subnets cause scaling problems?
5) In AcmeShop, which tier should be in isolated subnets and why?

## Hands-on (optional)

1) Design 6 subnets for AcmeShop across 2 AZs (public/app/db). Pick CIDRs.
2) Explain why NAT belongs in public subnets.

## Next

Next: [02.03 — Route Tables (Routing Logic)](03-route-tables.md)
