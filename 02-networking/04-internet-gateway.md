---
title: "02.04 - Internet Gateway (IGW)"
render_with_liquid: false
---

# 02.04 — Internet Gateway (IGW)

An Internet Gateway is the VPC component that makes “public internet” possible.

## 1) What an Internet Gateway is

An **Internet Gateway (IGW)** is a managed AWS component that enables communication between a VPC and the internet.

You:

- attach an IGW to a VPC
- add routes to the IGW in relevant route tables

Important:

- IGW is a **routing target**, not a firewall.

## 2) What IGW enables (inbound + outbound)

IGW enables:

- inbound traffic from the internet to public resources
- outbound traffic from public resources to the internet

For IPv4, remember:

- your instances primarily have **private** IPs
- “public IPv4” is mapped for internet reachability

## 3) The 3 requirements for inbound IPv4 internet access

For a resource (like an EC2 instance) to be reachable from the internet over IPv4, you typically need:

1) The subnet route table has `0.0.0.0/0 → IGW`
2) The resource has a **public IPv4** (or Elastic IP)
3) Security allows it (security group + NACL)

Missing any one breaks inbound access.

For ALB:

- you choose an internet-facing ALB
- you place it in public subnets
- you allow inbound 443 from the internet

## 4) IGW is not a security control

IGW does not decide what is allowed.

Security is enforced by:

- **security groups** (primary control)
- **NACLs** (subnet guardrails)
- **IAM** (who can change rules)

## 5) AcmeShop placement (correct design)

Correct pattern:

- ALB in public subnets (internet-facing)
- app servers in private subnets
- DB in isolated private DB subnets

Only the ALB should be internet-facing.

## 6) IPv6 note: egress-only internet gateway

For IPv6 outbound-only, AWS provides an **egress-only internet gateway**.

You should know the term and why it exists:

- IPv6 addresses are globally routable
- egress-only helps prevent inbound connections while allowing outbound

## 7) Troubleshooting: “my public instance can’t reach the internet”

Check:

1) Does the subnet have the IGW default route?
2) Does the instance have a public IPv4 or EIP?
3) Do SG and NACL allow outbound/inbound return traffic?
4) Is the OS firewall blocking it?

## 8) Common mistakes

- Attaching an IGW but forgetting to update route tables
- Accidentally making DB subnets public via route table association
- Confusing routing (IGW) with security (SG/NACL)

## Summary

- IGW connects a VPC to the public internet via routing
- Inbound internet requires routes + public IPs + security rules
- Keep the app and DB tiers private; expose only the load balancer

## Checkpoint questions

1) What does an IGW do and where is it referenced?
2) List the 3 requirements for inbound IPv4 reachability.
3) Why should the database tier not be internet-facing?
4) Why is IGW not considered a firewall?

## Hands-on (optional)

1) Explain why “public subnet + no public IP” results in no inbound reachability.
2) Sketch the minimum security group rules for an internet-facing ALB.

## Next

Next: [02.05 — NAT Gateway](05-nat-gateway.md)
