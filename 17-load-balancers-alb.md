---
title: "AWS Fundamentals: 17 - Load Balancers (ALB)"
render_with_liquid: false
---

# Lesson 17 — Load Balancers (ALB) Deep Dive

## 1) What it is

An **Application Load Balancer (ALB)** distributes HTTP/HTTPS traffic across multiple targets.

ALB is Layer 7 (application layer).

Targets can be:

- EC2 instances
- IP addresses
- (in some architectures) serverless targets

## 2) Why it’s needed

For a real web application you need:

- one stable public entry point
- ability to run multiple app instances
- health checks and automatic failover
- scaling without changing DNS/IPs every time

ALB enables all of this.

## 3) Where it fits in AcmeShop

AcmeShop traffic path:

User → Route 53 → **ALB** → App (EC2/ASG or EKS) → RDS

Placement:

- ALB is internet-facing in **public subnets** across 2 AZs
- App targets are in **private subnets**

## 4) How it works (beginner → advanced)

### Beginner: listeners and target groups

ALB has:

- **listeners** (ports/protocols like 80/443)
- **rules** (how to route)
- **target groups** (where to send traffic)

Simple flow:

1) Client connects to ALB
2) ALB chooses a healthy target
3) ALB forwards the request
4) Target responds

### Intermediate: health checks

ALB continuously checks target health.

If a target fails health checks:

- ALB stops sending traffic to it

This is a huge availability improvement.

### Intermediate: routing features

ALB can route based on:

- path (example: `/api` vs `/images`)
- host header (example: `api.acmeshop.com`)

This is used heavily in microservices.

### Advanced: TLS termination and security

Common secure setup:

- ALB terminates HTTPS (TLS)
- Internal traffic to app can be HTTP or HTTPS depending on requirements

You must understand:

- certificates (managed via ACM in many setups)
- security groups controlling access

### Advanced: target types and architectures

ALB targets can be:

- instances (simple)
- IP targets (useful for containers or non-EC2 targets)

This flexibility is why ALB appears everywhere.

## 5) Operational and design choices (advanced practical)

### Internet-facing vs internal ALB

- Internet-facing: public entry point
- Internal: only reachable within VPC (used for internal services)

### Sticky sessions (use carefully)

Sticky sessions keep a user on the same target.

This can help some legacy apps but can harm scalability.

Prefer stateless apps when possible.

### Access logs and observability

ALB can produce access logs.

These logs are extremely useful for:

- troubleshooting
- security investigations

## 6) Common mistakes beginners make

- Deploying ALB in only one subnet/AZ
- Wrong health check path causing all targets to look unhealthy
- Putting app servers public when ALB should be the only public entry
- Over-permissive security group rules

## 7) Interview explanation

"I use an ALB as the internet-facing entry point for HTTP/HTTPS, deployed across multiple AZ subnets. It routes requests to healthy targets in private subnets using target groups and health checks. I use host/path-based routing when needed and terminate TLS at the ALB with managed certificates. The ALB integrates with Auto Scaling so traffic automatically spreads across scaled instances."

## Summary

- ALB is the standard Layer 7 entry point
- Health checks + routing rules improve resilience and flexibility
- Keep ALB public and app targets private

## Checkpoint questions

1) What are listeners and target groups in an ALB?
2) Why are health checks critical?
3) In AcmeShop, why should ALB be public but app servers be private?
4) What is path-based routing used for?

## Next

Next: [Lesson 18 — Route 53 (DNS) Deep Dive](18-route53.md)
