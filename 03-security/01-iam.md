---
title: "03.01 - IAM (Identity and Access Management)"
render_with_liquid: false
---

# 03.01 — IAM (Identity and Access Management)

IAM is the most important AWS service to master because it controls who can do what. Most cloud incidents are not “AWS got hacked,” they’re “someone got permissions they shouldn’t have” or “a sensitive resource was exposed.”

## 1) What IAM is (accurate definition)

**IAM (Identity and Access Management)** is AWS’s system for:

- **authentication**: who is making the request?
- **authorization**: is the request allowed?

Every AWS API call is evaluated like:

“Is this principal allowed to perform this action on this resource under these conditions?”

Also important:

- IAM is primarily **control plane security** (who can change AWS resources).

## 2) The “four parts” of every permission decision

When you read an IAM policy, always look for:

- **Principal**: who is calling (user/role/service)
- **Action**: what API call (example: `s3:GetObject`)
- **Resource**: what you act on (ARNs)
- **Condition**: extra rules (optional)

Default rule:

- Everything is **implicitly denied** unless explicitly allowed.

## 3) IAM identity types (humans vs workloads)

### Root user

- The account owner identity.
- Unlimited power.

Rules:

- enable MFA
- do not use for daily work

### IAM users

Long-term identities that can have:

- console password
- access keys (CLI/SDK)

In modern orgs, IAM users are used less for humans.

### IAM groups

Groups are a convenience:

- they collect users
- they attach policies to many users at once

### IAM roles (the best-practice default)

Roles are meant to be **assumed**.

When assumed, they provide **temporary credentials** via STS.

Roles are used for:

- EC2/ECS/EKS workloads calling AWS APIs
- CI/CD pipelines deploying
- cross-account access
- federation (SSO)

Roles have two policy concepts (don’t mix them):

- **Trust policy**: who can assume the role
- **Permissions policy**: what the role can do after it’s assumed

### Service-linked roles (advanced awareness)

Some AWS services create special roles to operate on your behalf.

You should recognize the term even if you don’t create them manually.

## 4) Policy types you’ll see in the real world

AWS permission outcomes are influenced by multiple policy types:

- **Identity-based policies** (on users/groups/roles)
- **Resource-based policies** (on resources like S3 buckets, KMS keys)
- **Permission boundaries** (limit max permissions for an identity)
- **SCPs** in AWS Organizations (account/OU guardrails)
- **Session policies** (limit a single assumed-role session)

Key mindset:

- some policies **grant** permissions (allows)
- some policies **limit** permissions (guardrails)

We’ll go deep in the next lesson.

## 5) How humans should access AWS (beginner → production)

For learning, you may use:

- IAM users (carefully)

In real organizations, humans usually use:

- **IAM Identity Center (SSO)**

Why:

- central identity (often integrated with corporate IdP)
- short-lived sessions
- better control and auditing

## 6) How workloads should access AWS (the right pattern)

Workloads (EC2/EKS) should use:

- IAM roles + temporary credentials

Avoid:

- hard-coded access keys in code
- access keys in environment variables
- access keys in config files on servers

## 7) IAM in AcmeShop (practical mapping)

AcmeShop needs identities for:

- admins/developers (human access)
- app servers to access:
	- S3 (product images)
	- CloudWatch (logs/metrics)

Correct baseline:

- humans use SSO / controlled roles
- app tier uses an instance role (EC2) or workload identity (EKS)

## 8) Core best practices (the ones that matter)

- Least privilege (start narrow; expand only when needed)
- MFA for privileged operations
- Prefer roles and temporary credentials
- Separate accounts (dev/prod) to reduce blast radius
- Audit changes (CloudTrail) and alert on risky actions

## 9) Common IAM mistakes

- Root used daily
- Sharing credentials
- Giving broad admin permissions everywhere “for speed”
- Confusing trust policy vs permissions policy
- Not using guardrails (SCPs / boundaries) in multi-account setups

## Summary

- IAM is the security control plane: who can call which AWS APIs
- Roles + STS temporary credentials are the safest default
- Learn the language: principal, action, resource, condition

## Checkpoint questions

1) Authentication vs authorization — what’s the difference?
2) Why is “implicit deny” important in AWS security?
3) List 4 IAM identity types and their use cases.
4) Trust policy vs permissions policy — explain clearly.
5) Why are roles preferred over access keys for workloads?

## Hands-on (optional)

1) Write down the exact AWS permissions AcmeShop app servers need (S3 read/write to a prefix + CloudWatch logs).
2) Sketch a role model: which roles exist for humans vs workloads?

## Next

Next: [03.02 — IAM Policy Evaluation + Conditions (Deep Dive)](02-iam-policy-evaluation-and-conditions.md)
