---
title: "AWS Fundamentals: 04 - Subnets (Public vs Private)"
render_with_liquid: false
---

# Lesson 04 — Subnets (Public vs Private)

## 1) What it is

A **subnet** is a smaller IP range inside a VPC.

Key fact:

- A subnet belongs to **one AZ**.

## 2) Why it’s needed

Subnets let you:

- separate tiers (public entry vs private app vs private database)
- control routing and security boundaries
- spread across AZs for availability

## 3) Where it fits in AcmeShop

We create (at minimum) six subnets:

- Public subnet in AZ-A (ALB + NAT)
- Public subnet in AZ-B (ALB + NAT)
- Private app subnet in AZ-A (EC2/EKS)
- Private app subnet in AZ-B (EC2/EKS)
- Private DB subnet in AZ-A (RDS)
- Private DB subnet in AZ-B (RDS)

## 4) Public vs private (the correct definition)

### Public subnet

A subnet is effectively public when:

- its route table has `0.0.0.0/0 → Internet Gateway`

### Private subnet

A subnet is private when:

- it does NOT have a direct route to the Internet Gateway

Important:

- Public/private is mainly routing
- Security groups still matter a lot

## 5) IP addressing details (beginner → advanced)

### Beginner: your instances get private IPs

Every EC2 instance gets a private IP from the subnet range.

### Intermediate: public IP is optional

Public subnet does not automatically mean instances are internet-reachable.

For inbound internet access, an instance also needs:

- a public IPv4 address (or Elastic IP)
- security group allowing the inbound traffic

### Advanced: AWS reserves IPs in each subnet

In each subnet, AWS reserves some IP addresses.

Practical impact:

- very small subnets can run out of usable IPs faster than you expect

## 6) Subnet design best practices

- Spread across 2+ AZs
- Keep database subnets separate
- Keep app subnets private
- Keep only the load balancer public

## 7) Common mistakes beginners make

- Confusing “public subnet” with “everything is public now”
- Putting RDS in a public subnet
- Using one subnet for everything
- Creating subnets in only one AZ

## 8) Interview explanation

"Subnets are AZ-scoped IP ranges inside a VPC. I design public subnets for internet-facing components like ALB and NAT, private subnets for application servers, and isolated private subnets for databases. Public vs private is determined by route tables, and access is additionally controlled by security groups and NACLs."

## Summary

- Subnets split your VPC and enforce tiering
- Public vs private is about routing
- Multi-AZ subnets enable availability

## Checkpoint questions

1) Why is a subnet always tied to one AZ?
2) What makes a subnet “public” in AWS?
3) Why should databases live in separate private subnets?
4) Name 2 common subnet design mistakes.

## Next

Next: [Lesson 05 — Route Tables (How Routing Works)](05-route-tables.md)
