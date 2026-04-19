---
title: "03.03 - IAM Roles and STS"
render_with_liquid: false
---

# 03.03 — IAM Roles + STS (AssumeRole) Deep Dive

Roles + STS are the core of modern AWS access. If you understand them deeply, you can avoid most credential mistakes.

## 1) What STS does

**STS (Security Token Service)** issues **temporary credentials**.

Temporary credentials:

- expire automatically
- are tied to an assumed role session
- can be audited

The most common STS pattern is:

- assume a role → get temporary credentials → call AWS APIs

## 2) Why roles + STS are better than access keys

Long-lived access keys are risky:

- they can leak
- they don’t expire quickly

Temporary role credentials are safer because:

- they expire
- you can force re-auth (MFA/SSO)
- you can scope sessions with conditions

## 3) Trust policy vs permissions policy (don’t mix)

Roles have two different policy concerns:

- **Trust policy** (who can assume):
	- the “door policy”
	- defines which principals can call STS to assume the role

- **Permissions policy** (what you can do after):
	- the “what you can do inside” policy

Both must be correct.

## 4) How a role is assumed (high-level flow)

1) A principal (user/service) requests `AssumeRole` (or similar)
2) STS checks the role trust policy
3) If allowed, STS returns temporary credentials
4) API calls are signed using those temporary credentials
5) IAM evaluates permissions for every API call

## 5) Workload roles: EC2 instance role (AcmeShop)

AcmeShop app servers should access S3 and CloudWatch using an instance role.

Pattern:

- create a role with permissions to S3 + CloudWatch
- attach it to EC2 (instance profile)
- the instance retrieves temporary credentials automatically
- the app uses those credentials without storing keys

Security note:

- protect instance metadata access (modern best practice is to use IMDSv2)

## 6) Cross-account access (production default)

Common real-world pattern:

- CI/CD in one account
- production workloads in another

Flow:

- pipeline assumes a deployment role in prod
- trust policy permits that principal
- permissions policy limits what deploy can do

This is how you keep strong boundaries while still enabling automation.

## 7) Federation (advanced awareness)

Humans often authenticate via an identity provider:

- SAML federation
- OIDC / web identity
- IAM Identity Center

These mechanisms also end up as “assume role and get temporary credentials.”

## 8) Role sessions (auditing + safety)

When you assume a role, you create a session.

Security-relevant details:

- session duration
- session name (auditing clarity)
- conditions that require MFA
- session tags (advanced ABAC patterns)

## 9) Common mistakes

- Trust policy too broad (“anyone can assume”)
- Trusting the wrong principal (wrong account/role)
- Using access keys for automation instead of assuming roles
- Forgetting that trust and permissions are separate problems

## Summary

- STS issues temporary credentials
- Roles + STS are the foundation of secure AWS access
- Trust policy controls who can assume; permissions control what can be done

## Checkpoint questions

1) What does STS do?
2) Why are temporary credentials safer than long-lived keys?
3) Trust policy vs permissions policy — explain again, clearly.
4) In AcmeShop, where should we use IAM roles?
5) Why is cross-account access a best practice in organizations?

## Hands-on (optional)

1) Define an “AcmeShopAppRole” and list its minimal permissions.
2) Define a “ProdDeployRole” and describe who should be allowed to assume it.

## Next

Next: [03.04 — Security Groups](04-security-groups.md)
