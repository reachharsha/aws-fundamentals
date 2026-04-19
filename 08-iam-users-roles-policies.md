---
title: "AWS Fundamentals: 08 - IAM (Users, Roles, Policies)"
render_with_liquid: false
---

# Lesson 08 — IAM (Users, Roles, Policies) Deep Dive

IAM is the most important AWS service to master. It controls who can do what.

## 1) What it is

**IAM (Identity and Access Management)** controls:

- **authentication**: who are you?
- **authorization**: what are you allowed to do?

In AWS, access decisions are made using **policies**.

## 2) Why it’s needed

Without IAM, anyone could:

- delete infrastructure
- read private data
- create expensive resources

IAM gives you:

- least-privilege access
- separation of duties
- safe automation via roles

## 3) IAM mental model (beginner)

### Core vocabulary

- **Principal**: the identity making a request (user/role/service)
- **Action**: what you want to do (example: `s3:GetObject`)
- **Resource**: what you want to access (example: a bucket or object ARN)
- **Policy**: rules that allow/deny actions on resources

### Default rule

Everything is **implicitly denied** unless explicitly allowed.

## 4) IAM building blocks (beginner → advanced)

### IAM Users (humans)

An IAM user is a long-term identity.

Credentials can include:

- password (console)
- access keys (CLI/SDK)

Best practice: avoid long-term access keys when possible.

### IAM Groups (organize users)

Groups attach policies to many users.

Example:

- `Developers` group
- `ReadOnly` group

### IAM Roles (the most important concept)

A role is an identity that is **assumed** and provides **temporary credentials**.

Roles are used for:

- EC2/EKS workloads accessing AWS services
- CI/CD pipelines
- cross-account access

Key pieces:

- **Trust policy**: who is allowed to assume the role
- **Permissions policy**: what the role can do after assumption

### Advanced: AWS IAM Identity Center (SSO)

For organizations, Identity Center is often the preferred way to give humans access.

Benefits:

- central login
- easier user lifecycle management
- short-lived sessions

## 5) Policies (deep)

### Policy structure (beginner)

Policies are JSON documents with statements.

Core fields:

- Effect: Allow or Deny
- Action: what API calls
- Resource: what ARNs
- Condition: optional rules (MFA required, source IP, tags, etc.)

### Policy evaluation logic (intermediate)

Decision rules:

1) Start with **implicit deny**
2) If there is an explicit **allow**, it becomes allowed
3) If there is any explicit **deny**, deny wins

This is why “Deny” is extremely powerful.

### Identity-based vs resource-based policies

- Identity-based: attached to users/groups/roles
- Resource-based: attached to resources (example: S3 bucket policy)

Resource-based policies are common for cross-account access.

### Advanced: conditions and ABAC

**Conditions** let you build safer policies.

Example ideas:

- require MFA
- restrict to specific source IPs
- restrict by tags

**ABAC (Attribute-Based Access Control)** uses tags to control permissions at scale.

Example:

- allow developers to manage resources tagged `Project=AcmeShop`

### Advanced: permission boundaries and SCPs

As you become more “enterprise” you will see:

- **Permission boundaries**: maximum allowed permissions for an IAM principal
- **SCP (Service Control Policy)** in AWS Organizations: maximum allowed actions for accounts/OU

These are guardrails.

They do not grant permissions — they only limit.

## 6) IAM in AcmeShop (real patterns)

### App servers (EC2) need permissions

The AcmeShop application may need to:

- read/write objects in S3 (product images)
- write logs/metrics

Correct approach:

- attach an **IAM role** to EC2
- grant only required permissions

Avoid:

- storing access keys on the server

### CI/CD and automation

Automation should use roles too.

Example:

- a pipeline assumes a deployment role in the production account

## 7) Common mistakes beginners make

- Using the root user regularly
- Sharing credentials between people
- Creating broad policies like `Action:* Resource:*`
- Putting long-term access keys on servers
- Confusing “who can assume the role” (trust policy) with “what role can do” (permissions)

## 8) Interview explanation

"IAM controls authentication and authorization in AWS. I use IAM Identity Center or IAM users for human access, and IAM roles with temporary credentials for applications and automation. Permissions are defined in JSON policies, evaluated with implicit deny by default, explicit allow to grant access, and explicit deny overriding everything. I design for least privilege and use guardrails like permission boundaries and Organizations SCPs when operating at scale."

## Summary

- IAM is how AWS decides who can do what
- Prefer roles and temporary credentials
- Learn policy evaluation and the difference between trust policy vs permissions

## Checkpoint questions

1) What is the difference between authentication and authorization?
2) Why are IAM roles preferred over long-term access keys for servers?
3) Explain implicit deny vs explicit allow vs explicit deny.
4) What is the difference between a role trust policy and a permissions policy?
5) What problem do SCPs solve in a multi-account setup?

## Next

Next: [Lesson 09 — Security Groups (Stateful Firewall)](09-security-groups.md)
