---
title: "03.05 - NACLs (Network ACLs)"
render_with_liquid: false
---

# 03.05 — NACLs (Network ACLs)

NACLs are the subnet-level firewall in AWS. They’re powerful, but also easy to misconfigure.

## 1) What a NACL is

A **Network ACL (NACL)** is a firewall that applies at the **subnet** boundary.

Every subnet must be associated with a NACL.

## 2) NACL vs security group (the differences that matter)

- NACLs are **stateless**
- NACLs support **allow and deny** rules
- NACL rules are evaluated in order: **first match wins**

Security groups (by comparison):

- are stateful
- are allow-only
- apply to resources (ENIs), not subnets

## 3) Stateless behavior (why it breaks people)

Stateless means:

- allowing inbound does not automatically allow return traffic

So for a working connection you must allow:

- inbound request
- outbound response

This is the #1 reason custom NACLs accidentally break applications.

## 4) Rule order and default behavior

NACL rules have numbers (priority).

Evaluation:

- start at the lowest number
- first match wins

Default NACLs are often permissive.

Custom NACLs are where you need discipline.

## 5) The “ephemeral port” trap (advanced but practical)

Return traffic often uses high-numbered ephemeral ports.

If you write NACL rules that allow only “well-known ports” and forget ephemeral ports:

- random things fail

Security groups hide this complexity because they are stateful.

## 6) When NACLs are useful (real use cases)

In many architectures, security groups are the main control.

NACLs are useful for:

- coarse guardrails (“DB subnets never accept inbound from public subnet CIDRs”)
- blocking known-bad IP ranges
- extra defense-in-depth where required

## 7) AcmeShop guidance

Practical approach:

- use SGs for tier-to-tier controls
- use NACLs only for simple, coarse boundaries (optional)

If you can’t explain every NACL rule and why it won’t break return traffic, keep it simple.

## 8) Troubleshooting NACL issues

If SG rules look correct but traffic still fails:

- check the subnet NACL inbound/outbound
- use VPC Flow Logs to see ACCEPT/REJECT decisions

## 9) Common mistakes

- Using NACLs for fine-grained app security (hard to manage)
- Forgetting return traffic rules
- Breaking ephemeral ports
- Creating “deny all” without understanding impact

## Summary

- NACLs are stateless ordered allow/deny rules at the subnet level
- They are good guardrails, but easy to misuse
- Use SGs for most application-layer segmentation

## Checkpoint questions

1) Name 3 differences between SGs and NACLs.
2) Why do NACLs require both inbound and outbound rules for a connection?
3) What does “first match wins” mean?
4) Why do ephemeral ports matter?
5) In AcmeShop, where would you use NACLs (if at all)?

## Hands-on (optional)

1) Design a simple NACL for DB subnets that allows only app-subnet CIDR inbound on the DB port, plus required return traffic.
2) Explain why “deny all inbound from 0.0.0.0/0” is not enough to guarantee security.

## Next

Next: [04.01 — EC2 (Compute)](../04-compute/01-ec2.md)
