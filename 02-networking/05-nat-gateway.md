---
title: "02.05 - NAT Gateway"
render_with_liquid: false
---

# 02.05 — NAT Gateway

Private subnets are great for security, but private workloads still need outbound access. NAT Gateway is the standard AWS solution for that (for IPv4).

## 1) What a NAT Gateway is

A **NAT Gateway** allows resources in private subnets to access the internet **outbound** over IPv4, without being reachable **inbound** from the internet.

NAT = Network Address Translation.

High-level behavior:

- private instance sends outbound traffic
- NAT translates the source to its public EIP
- return traffic is mapped back to the private instance

Important limitation:

- NAT Gateway does not support inbound connections from the internet to your private instances.

## 2) Why private workloads need NAT

Your app servers might need outbound access for:

- OS updates
- pulling packages and dependencies
- calling third-party APIs
- downloading artifacts

But you still want:

- no inbound internet path to app servers

## 3) Required components (the “wiring”)

For NAT to work you need:

- NAT Gateway in a **public subnet**
- an **Elastic IP (EIP)** attached to the NAT Gateway
- public subnet route table: `0.0.0.0/0 → IGW`
- private subnet route table: `0.0.0.0/0 → NAT`

If any one is missing, egress breaks.

## 4) NAT Gateway placement and availability

NAT Gateways are AZ-specific in the sense that they live in a subnet (which is AZ-scoped).

Best practice for production:

- deploy **one NAT Gateway per AZ**
- route each private subnet to the NAT in the **same AZ**

Why:

- reduces cross-AZ dependency
- avoids cross-AZ data transfer costs for egress
- improves resilience (AZ failure doesn’t remove all egress)

## 5) IPv6 note (avoid confusion)

NAT Gateway is primarily an IPv4 egress tool.

For IPv6 outbound-only internet access, AWS typically uses an **egress-only internet gateway**.

## 6) Cost reality (what becomes expensive)

NAT Gateways can become expensive because:

- hourly charge per NAT
- data processing charges
- potential cross-AZ data transfer (if you route private subnets to a NAT in another AZ)

High-value optimization:

- use **VPC endpoints** for AWS services (S3, CloudWatch, SSM, etc.)
- keep AWS-service traffic off NAT when possible

## 7) Troubleshooting NAT (common failure modes)

If private instances can’t reach the internet:

1) Does the private subnet route table send `0.0.0.0/0` to NAT?
2) Is NAT in a public subnet that has `0.0.0.0/0 → IGW`?
3) Does NAT have an EIP?
4) Do NACLs allow outbound + return traffic?
5) Is the instance security group allowing outbound (if you restricted it)?

## 8) Common mistakes

- Putting NAT in a private subnet
- Using one NAT for all AZs without understanding failure/cost impact
- Sending heavy S3 traffic through NAT instead of using an endpoint

## Summary

- NAT Gateway enables outbound IPv4 internet for private subnets
- Place NAT in public subnets and route private subnets to it
- Use per-AZ NAT and endpoints to improve resilience and reduce cost

## Checkpoint questions

1) What problem does a NAT Gateway solve?
2) Why must NAT be placed in a public subnet?
3) Why does “NAT per AZ” improve both resilience and cost?
4) Name 3 common NAT troubleshooting checks.
5) How do VPC endpoints reduce NAT cost?

## Hands-on (optional)

1) Write the exact public and private route table entries required for NAT.
2) Explain what happens if you route private subnet A to NAT in AZ B.

## Next

Next: [02.06 — VPC Endpoints (Private AWS Service Access)](06-vpc-endpoints.md)
