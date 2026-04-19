---
title: "01.03 - AWS Accounts and Access"
render_with_liquid: false
---

# 01.03 — AWS Accounts and Access (Root, MFA, Console/CLI)

## 1) What an AWS account is

An **AWS account** is the primary boundary for:

- billing
- security
- resource ownership

Everything you create (VPCs, EC2, RDS, S3 buckets) belongs to an account.

This is why accounts are commonly used to separate:

- dev vs prod
- teams and workloads
- high-risk vs low-risk environments

## 2) Root user vs admin (non-negotiable)

### Root user

- the account owner identity
- unlimited power

Rules:

- enable MFA on root
- do not use root day-to-day
- treat root as break-glass only

### Admin identity

Create a separate admin identity for daily work.

In real organizations, humans typically use:

- IAM Identity Center (SSO)

In small labs, you might use:

- IAM users

But aim to move toward:

- roles + temporary credentials

## 3) Identity types you will see in AWS

At a high level:

- root user (break-glass)
- IAM users (long-lived)
- IAM roles (assumed, temporary credentials)
- SSO/Identity Center users mapped to roles

The modern AWS pattern is:

- humans assume roles via SSO
- workloads use roles automatically

## 4) Credentials: long-lived vs temporary

Credential types:

- console passwords
- access keys (for CLI/SDK)
- temporary credentials (STS assume-role sessions)

Best-practice direction:

- prefer temporary credentials
- minimize long-lived access keys

## 5) How you interact with AWS

Three interfaces:

- console
- CLI
- SDK

Everything is API-driven.

Operational implication:

- automation is not optional in real teams

## 6) Multi-account strategy (how organizations stay sane)

As systems grow, one account becomes:

- noisy
- risky
- hard to govern

Multi-account helps:

- reduce blast radius
- separate environments
- enable governance and guardrails

Common structure:

- dev account
- prod account
- shared services / networking account
- logging/security account

This is often implemented using AWS Organizations.

## 7) Cost awareness: accounts as cost boundaries

Accounts are also cost boundaries:

- you can track spend per environment
- you can apply budgets/alerts per account

Without cost guardrails, pay-as-you-go can surprise you.

## 8) How this fits AcmeShop

Beginner setup:

- one account for learning

Production-style setup:

- dev account
- prod account
- centralized logging/security account

## 9) Common beginner mistakes

- using root every day
- no MFA
- sharing credentials
- storing access keys on laptops/servers without controls
- giving `AdministratorAccess` forever

## Summary

- AWS accounts are the primary boundary for security and billing
- root is break-glass; MFA is mandatory
- mature setups use roles + temporary credentials + multi-account structure

## Checkpoint questions

1) What boundaries does an AWS account represent?
2) Why should the root user not be used day-to-day?
3) Long-lived keys vs temporary credentials: which is safer and why?
4) Why do organizations use multiple AWS accounts?
5) How do accounts help with cost control?

## Hands-on (optional)

1) Define a 3-account model for AcmeShop (dev/prod/logging) and what goes where.
2) Write a “root usage policy” for your team.

## Next

Next: [01.04 — Shared Responsibility Model](04-shared-responsibility-model.md)
