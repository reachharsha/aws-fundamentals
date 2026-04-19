---
title: "03.02 - IAM Policy Evaluation and Conditions"
render_with_liquid: false
---

# 03.02 — IAM Policy Evaluation + Conditions (Deep Dive)

This is the lesson that turns “I can copy a policy from a blog” into “I can reason about IAM decisions.”

## 1) Policy anatomy (beginner)

An IAM policy is JSON with one or more **statements**.

Each statement usually contains:

- **Effect**: `Allow` or `Deny`
- **Action**: API actions (example: `s3:GetObject`)
- **Resource**: ARNs (example: `arn:aws:s3:::acmeshop-assets/images/*`)
- **Condition** (optional): extra constraints

Key mindset:

- policies are about AWS API calls, not “screens in the console.”

## 2) Identity-based vs resource-based policies

### Identity-based

Attached to:

- users
- groups
- roles

They say:

- what this identity can do

### Resource-based

Attached to the resource.

Examples:

- S3 bucket policy
- KMS key policy

They say:

- who can access this resource

Resource policies are very common in cross-account access.

## 3) The three core evaluation rules (must internalize)

You can model IAM evaluation like this:

1) Start with **implicit deny**
2) If there is at least one matching **allow**, the request can become allowed
3) If there is any matching **explicit deny**, the request is denied (deny wins)

So:

- an explicit deny overrides all allows

## 4) Guardrails that limit permissions (advanced but common)

In real organizations, “having an allow” is not always enough.

Two common limiting layers:

- **SCPs (Service Control Policies)** in AWS Organizations
- **Permission boundaries** for roles/users

Critical concept:

- SCPs and boundaries do **not** grant permissions.
- They only define the **maximum** permissions possible.

So the effective permissions are an intersection of:

- what your identity/resource policies allow
- minus what guardrails deny/limit

## 5) Conditions: where least privilege becomes powerful

Conditions let you say “allow, but only if …”.

Common patterns:

- require MFA for sensitive actions
- restrict by source IP (for human access)
- restrict access to calls that come through a specific VPC endpoint
- restrict by tags (ABAC)
- restrict region usage (example: only `ap-south-1`)

ABAC idea:

- allow engineers to manage only resources tagged `Project=AcmeShop`

## 6) Wildcards and “why least privilege is hard”

Avoid overly broad patterns unless you are intentionally building an admin role:

- `Action: *`
- `Resource: *`

Better approach:

- start from exact actions your workflow needs
- scope resources (bucket prefix, specific role, specific parameter)
- add conditions for additional safety

Also be careful with:

- `NotAction` / `NotResource` (powerful but easy to misuse)

## 7) AcmeShop example: app access to S3 images

Requirement:

- app can read/write only `s3://acmeshop-assets/images/*`

Least privilege approach:

- allow only required actions
- restrict to that prefix
- optionally require access through the S3 VPC endpoint

## 8) Debugging “AccessDenied” (real workflow)

When access fails, common causes are:

- missing allow
- explicit deny
- wrong ARN in `Resource`
- condition mismatch (context not present or not matching)
- blocked by SCP or permission boundary
- blocked by a resource policy (S3/KMS)

Practical tools:

- IAM Policy Simulator
- CloudTrail event history (look for AccessDenied)
- `aws sts get-caller-identity` (confirm who you are)

## Summary

- Policy evaluation: implicit deny → allow → explicit deny wins
- Conditions and ABAC enable safer access at scale
- SCPs and permission boundaries are guardrails that limit permissions

## Checkpoint questions

1) What wins: explicit allow or explicit deny?
2) Identity-based vs resource-based: what problem does each solve?
3) Name 5 condition patterns that reduce risk.
4) Do SCPs grant permissions? Explain.
5) List 5 common reasons for `AccessDenied`.

## Hands-on (optional)

1) Write an English-language policy for AcmeShop app servers: what actions + what resources?
2) Add two conditions you would use to reduce risk (MFA? VPC endpoint? tags?).

## Next

Next: [03.03 — IAM Roles + STS (AssumeRole) Deep Dive](03-iam-roles-and-sts.md)
