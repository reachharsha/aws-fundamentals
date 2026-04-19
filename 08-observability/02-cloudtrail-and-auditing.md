---
title: "08.02 - CloudTrail and Auditing"
render_with_liquid: false
---

# 08.02 — CloudTrail and Auditing (Who Did What?)

## 1) What CloudTrail is

**CloudTrail** records AWS API activity.

It helps answer:

- who made a change?
- what changed?
- when did it happen?
- from where was it called?

CloudTrail is a core security and governance control. Without it, incident response becomes guesswork.

## 2) CloudWatch vs CloudTrail (must know)

- CloudWatch: operational telemetry (metrics/logs/alarms)
- CloudTrail: audit trail of AWS API calls

Both are important, but they solve different problems.

## 3) What CloudTrail actually records

CloudTrail records events such as:

- creating/updating/deleting AWS resources
- identity and permission changes
- API errors like `AccessDenied`

Practical value:

- you get attribution and timeline

## 4) Event types (important concepts)

You should know that there are different categories of events.

High-level categories:

- **management events**: control plane actions (create/modify resources)
- **data events**: high-volume access to data (service-dependent)

This matters because:

- cost and volume can differ a lot
- you decide what to enable based on your audit needs

## 5) Trails, retention, and centralization

CloudTrail can be configured to deliver logs for long-term storage and analysis.

Production patterns:

- multi-region logging (so you don’t miss activity in “unexpected regions”)
- centralize logs (single audit account) in multi-account environments
- retain logs long enough for investigations and compliance

## 6) AcmeShop incident workflows (how you actually use CloudTrail)

Examples:

- “Who opened the DB security group to the internet?”
- “Why did deployments start failing with AccessDenied?”
- “Was the root user used?”
- “Who deleted that load balancer / route table entry?”

Workflow mindset:

1) identify the impacted resource
2) search for recent change events
3) identify the principal (user/role)
4) build a timeline of actions

## 7) Guardrails: protect your logging

Common production guardrails:

- restrict who can disable CloudTrail
- alert on changes to CloudTrail configuration
- use org-level guardrails (SCPs) to prevent disabling audit trails

Because:

- attackers and accidents both try to erase evidence

## 8) Common mistakes

- not enabling/retaining audit logs
- assuming CloudWatch replaces CloudTrail
- collecting logs but never reviewing or alerting
- allowing admins to disable logging without controls

## Summary

- CloudTrail is your audit system for AWS API activity
- Use CloudWatch for operations and CloudTrail for security/governance
- Protect and centralize CloudTrail in production

## Checkpoint questions

1) What does CloudTrail record?
2) CloudWatch vs CloudTrail — what’s the difference?
3) What is the difference between management and data events (high level)?
4) Why should you restrict who can disable CloudTrail?
5) Give 2 AcmeShop incidents where CloudTrail is essential.

## Hands-on (optional)

1) Create an incident question: “Who changed X?” and list the steps you’d take to answer it.
2) Define a retention goal for audit logs and justify it.

## Next

Next: [09.01 — End-to-End Architecture (AcmeShop)](../09-architecture/01-end-to-end-architecture.md)
