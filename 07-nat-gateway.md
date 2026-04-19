---
title: "AWS Fundamentals: 07 - NAT Gateway"
render_with_liquid: false
---

# Lesson 07 — NAT Gateway (Private Subnet Outbound Internet)

## 1) What it is

A **NAT Gateway** allows resources in **private subnets** to access the internet **outbound**, without allowing inbound internet connections to those resources.

NAT = Network Address Translation.

## 2) Why it’s needed

Your private app servers often need outbound internet access for:

- OS updates
- downloading packages
- calling external APIs

But you still do NOT want the app servers directly reachable from the internet.

NAT gives you that safe middle ground.

## 3) Where it fits in AcmeShop

AcmeShop design:

- ALB is public
- App servers are private

App servers might still need outbound internet access. So:

- Private app subnets route to NAT gateway
- NAT gateway lives in a public subnet

## 4) How it works (beginner → advanced)

### Beginner: the basic routing picture

1) Private subnet route table: `0.0.0.0/0 → NAT Gateway`
2) NAT Gateway is in a public subnet
3) Public subnet route table: `0.0.0.0/0 → IGW`
4) NAT Gateway has an Elastic IP for internet egress

Result:

- Private instances can reach the internet
- Internet cannot initiate connections to private instances

### Intermediate: NAT is not a security control

NAT is about outbound routing.

You still enforce security using:

- security groups
- NACLs
- IAM

### Advanced: high availability and cost

Best practice for resilience:

- Create a NAT Gateway per AZ
- Route each private subnet to the NAT Gateway in the same AZ

Why:

- reduces cross-AZ dependency
- improves failure isolation

Cost note:

- NAT gateways typically have hourly + data processing charges

Advanced optimization concept:

- use **VPC endpoints** for AWS services (like S3) to reduce NAT traffic

## 5) NAT Gateway vs alternatives

### NAT Gateway vs Internet Gateway

- IGW: inbound + outbound for public resources
- NAT: outbound-only for private resources

### NAT Gateway vs NAT Instance

NAT instance is an EC2-based NAT (you manage patching, scaling, availability).

For most production use, NAT Gateway is simpler.

## 6) Common mistakes beginners make

- Putting NAT gateway in a private subnet (it must be in a public subnet)
- Routing private subnets directly to IGW
- Using a single NAT gateway for all AZs and ignoring failure isolation
- Paying huge NAT bills because S3 traffic goes over NAT unnecessarily

## 7) Interview explanation

"A NAT Gateway provides outbound internet access for instances in private subnets. Private route tables send 0.0.0.0/0 to the NAT, which sits in a public subnet with an Elastic IP and routes to the IGW. This allows patching and external API calls without exposing private instances to inbound internet traffic."

## Summary

- NAT enables outbound internet from private subnets
- Keep NAT in public subnets; keep apps private
- Use per-AZ NAT for better resilience

## Checkpoint questions

1) Why do private subnets need NAT?
2) Where should a NAT gateway be placed (public/private subnet) and why?
3) What is one reason NAT gateways can become expensive?
4) How do VPC endpoints help reduce NAT usage?

## Next

Next: [Lesson 08 — IAM (Users, Roles, Policies) Deep Dive](08-iam-users-roles-policies.md)
