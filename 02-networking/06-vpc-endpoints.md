---
title: "02.06 - VPC Endpoints"
render_with_liquid: false
---

# 02.06 — VPC Endpoints (Private Access to AWS Services)

VPC endpoints are one of the biggest “production-grade” improvements you can make to a VPC design because they keep AWS-service traffic private.

## 1) What a VPC endpoint is

A **VPC endpoint** lets resources in your VPC connect to supported AWS services **privately**, without sending traffic through:

- the public internet
- an Internet Gateway
- a NAT Gateway

This improves:

- security (no internet path required)
- cost (less NAT usage)

## 2) When you need endpoints (the real reason)

In real production:

- app servers should usually be in private subnets
- but those servers still need to call AWS APIs/services (S3, CloudWatch, SSM, ECR, etc.)

If you route all AWS-service traffic through NAT:

- you pay NAT costs
- you rely on outbound internet egress for AWS services

Endpoints create a cleaner architecture.

## 3) The two endpoint types (and what changes)

### A) Gateway endpoints

Supported (commonly):

- S3
- DynamoDB

How it works:

- you add a route to a prefix list in route tables
- traffic to the service goes through the endpoint

Notes:

- no security group is attached (it’s route-table based)

### B) Interface endpoints (PrivateLink)

Supported (many services):

- CloudWatch Logs
- SSM
- ECR (common for container workloads)
- many more

How it works:

- AWS creates an **ENI (network interface)** in your subnet
- you control access using a **security group** on the endpoint ENI
- optional: enable **private DNS** so standard AWS service names resolve to private endpoint IPs

Cost awareness:

- interface endpoints typically have hourly + data processing costs

## 4) AcmeShop: which endpoints make sense

AcmeShop private app servers commonly need:

- S3 (product images)
- CloudWatch (logs/metrics)
- SSM (secure access/management)

With endpoints, these calls can stay on private AWS networking.

## 5) Security model (where people get it wrong)

Endpoints reduce network exposure, but they do **not** replace IAM.

Think in layers:

- endpoint policy (optional): what can go through the endpoint
- security group (interface endpoints): who can connect to the endpoint ENI
- IAM policy: what the caller is allowed to do

Advanced pattern:

- restrict S3 bucket access to a specific VPC endpoint using policy conditions

## 6) Troubleshooting endpoints

If an endpoint “exists” but calls fail:

- Gateway endpoint:
	- did you associate it with the correct route tables?

- Interface endpoint:
	- does the endpoint SG allow inbound from the app SG?
	- is private DNS enabled (and do you expect it to be)?
	- are VPC DNS settings enabled?

Also remember:

- IAM permissions can still be the reason for failure.

## 7) Common mistakes

- Thinking endpoints replace IAM permissions
- Creating endpoints but forgetting route table associations (gateway endpoints)
- Blocking interface endpoint traffic with SG/NACL
- Not understanding the cost model (interface endpoints)

## Summary

- VPC endpoints provide private access to AWS services
- Gateway endpoints (S3/DynamoDB) are route-table based
- Interface endpoints (PrivateLink) use ENIs + security groups + private DNS
- IAM still controls permissions

## Checkpoint questions

1) Why would you prefer VPC endpoints over NAT for AWS-service traffic?
2) Gateway vs interface endpoints: what’s the biggest difference in how they work?
3) What does “private DNS” mean for an interface endpoint?
4) List 3 layers that can restrict access when using an endpoint.
5) In AcmeShop, which endpoints would you create first and why?

## Hands-on (optional)

1) Design an endpoint plan so AcmeShop app servers can access S3 and CloudWatch without NAT.
2) Explain why an interface endpoint needs a security group.

## Next

Next: [03.01 — IAM (Identity and Access Management)](../03-security/01-iam.md)
