---
title: "AWS Fundamentals: 06 - Internet Gateway (IGW)"
render_with_liquid: false
---

# Lesson 06 — Internet Gateway (IGW)

## 1) What it is

An **Internet Gateway (IGW)** is the component that lets a VPC communicate with the public internet.

It is attached to a VPC and used as a route table target.

## 2) Why it’s needed

Without an IGW:

- internet users cannot reach your public endpoints
- your public-facing services cannot send responses back

In most web architectures, you need an IGW so your **load balancer** can be reachable.

## 3) Where it fits in AcmeShop

AcmeShop uses an IGW so that:

- the ALB (in public subnets) can receive traffic from users
- NAT gateway (in public subnets) can access the internet for private subnets

## 4) How it works (beginner → advanced)

### Beginner: the 3 requirements for “public internet reachability”

For an EC2 instance (or other resource) to be reachable from the internet, you generally need:

1) Subnet route table: `0.0.0.0/0 → IGW`
2) The resource has a **public IPv4 address** (or Elastic IP)
3) Security controls allow the traffic (Security Group + NACL)

If any one of these is missing, inbound internet traffic will not work.

### Intermediate: what IGW does (and does NOT do)

IGW provides routing to/from the internet.

It does NOT:

- act like a firewall
- automatically make your instances secure

Security is still your job (SG/NACL/IAM).

### Advanced: IPv6 outbound-only uses a different component

For IPv6 outbound-only internet access, AWS provides an **egress-only internet gateway**.

In this course we focus mainly on IPv4, but you should know the term.

## 5) Common design patterns

### Pattern A: ALB public, app private (recommended)

- ALB in public subnets, reachable from internet via IGW
- App servers in private subnets, not reachable directly

This reduces attack surface.

### Pattern B: App servers public (not recommended for production)

You could put app servers directly in public subnets, but it increases risk.

In most production systems, the only public entry is:

- Load balancer

## 6) Troubleshooting mindset (routing vs security)

If a public endpoint doesn’t work, debug in this order:

1) Is there an IGW attached to the VPC?
2) Does the subnet route table point `0.0.0.0/0` to the IGW?
3) Does the resource have a public IP?
4) Do SG + NACL allow the traffic?

## 7) Common mistakes beginners make

- Adding IGW but forgetting the route in the route table
- Thinking an IGW is a security control (it isn’t)
- Putting a database in a subnet with an IGW route

## 8) Interview explanation

"An Internet Gateway attaches to a VPC and enables inbound/outbound internet connectivity for subnets that route 0.0.0.0/0 to it. For internet reachability you also need a public IP and correct security rules. I typically expose only a load balancer publicly and keep application and database tiers in private subnets."

## Summary

- IGW is the VPC’s door to the internet
- Public access requires routing + public IP + security rules
- Prefer “public ALB, private app, private DB”

## Checkpoint questions

1) What are the 3 requirements for an instance to be reachable from the internet?
2) Why is it risky to put databases in a public subnet?
3) Is an IGW a firewall? Why or why not?
4) In AcmeShop, which tier should be public?

## Next

Next: [Lesson 07 — NAT Gateway (Private Subnet Outbound Internet)](07-nat-gateway.md)
