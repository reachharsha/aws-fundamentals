---
title: "09.01 - End-to-End Architecture (AcmeShop)"
render_with_liquid: false
---

# 09.01 — End-to-End Architecture (AcmeShop)

This lesson connects everything you learned into one coherent system.

## 1) The system we’re building (baseline production web app)

AcmeShop is a 3-tier web application with a clean, scalable foundation:

- traffic entry: Route 53 + ALB
- compute: EC2 Auto Scaling (or EKS)
- database: RDS
- assets: S3
- observability: CloudWatch
- auditing: CloudTrail

This reference architecture is intentionally “boring” — because boring architectures are easier to operate.

## 2) The request path (end-to-end flow)

1) User requests `www.acmeshop.com`
2) Route 53 returns a DNS answer for the load balancer
3) ALB terminates TLS (HTTPS) and performs health checks
4) ALB routes the request to a healthy app target
5) App reads/writes transactional data in RDS
6) App reads/writes product images and exports in S3
7) Metrics/logs flow to CloudWatch
8) AWS API actions are recorded in CloudTrail

If you can narrate this flow clearly, you understand the “spine” of the system.

## 3) Network layout (VPC) and why it’s designed this way

One VPC with subnets spread across 2 AZs:

- public subnets:
	- ALB
	- NAT gateway
- private app subnets:
	- EC2/EKS
- private DB subnets:
	- RDS

Route tables (conceptually):

- public subnets: `0.0.0.0/0 → IGW`
- private app subnets: `0.0.0.0/0 → NAT` (for outbound updates/dependencies)
- private DB subnets: no direct internet route

Why split public vs private:

- reduce blast radius
- enforce “internet can only reach the load balancer”

Optional but common:

- VPC endpoints to reach AWS services privately (S3, CloudWatch, SSM)

## 4) Security layout (defense in depth)

### IAM (who can do what)

- humans: SSO / controlled roles
- workloads: IAM roles (temporary credentials)

### Network security (who can talk to what)

Security group model:

- ALB SG: inbound 443 from internet; outbound to App SG
- App SG: inbound from ALB SG; outbound to DB SG
- DB SG: inbound only from App SG

This creates clear tier isolation.

### Data security (protect the crown jewels)

- restrict DB access to app tier only
- use encryption for storage where required
- treat secrets and credentials as first-class security objects

## 5) Deployment and operations (how you keep it running)

What must be true for stable operations:

- health checks reflect real app health
- Auto Scaling can replace instances safely
- DB backups exist and restores are tested
- CloudWatch alarms notify you before customers do

## 6) Failure scenarios (the questions you should be able to answer)

### App instance failure

- ALB stops routing to unhealthy targets
- ASG replaces instances automatically

### AZ impairment

- ALB continues routing to the healthy AZ
- ASG maintains capacity in the remaining AZ

### Database failure

- with Multi-AZ enabled, RDS can fail over to standby

### Mistakes and incidents

- CloudTrail provides a timeline of changes
- CloudWatch provides operational signals and logs

## Summary

- AcmeShop is a standard, production-style baseline architecture
- The goal is to reason about flows, boundaries, and failure modes

## Checkpoint questions

1) List the full request path from user to database and back.
2) Why do we separate public and private subnets?
3) What are the three primary security layers in this architecture?
4) Name 4 failures this architecture can tolerate (with the right config).
5) What are 3 things you must monitor to operate this architecture safely?

## Hands-on (optional)

1) Draw the SG relationships for ALB → App → DB.
2) Define a minimal set of CloudWatch alarms you would treat as “page-worthy.”
3) Choose where you would store user uploads (S3? DB?) and justify.

## Next

Next: [09.02 — HA, Fault Tolerance, and Scaling](02-ha-ft-scaling.md)
