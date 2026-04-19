---
title: "AWS Fundamentals: 10 - NACLs (Network ACLs)"
render_with_liquid: false
---

# Lesson 10 — NACLs (Network ACLs)

## 1) What it is

A **Network ACL (NACL)** is a stateless firewall that applies at the **subnet** level.

Unlike security groups, NACLs:

- can **allow** and **deny**
- evaluate rules in order
- are **stateless**

## 2) Why it’s needed

Security groups are usually enough for many workloads.

NACLs are useful as:

- an extra “guardrail” layer
- a way to block known bad IP ranges at the subnet boundary
- a compliance control in some environments

## 3) Where it fits in AcmeShop

AcmeShop primarily relies on security groups for tier security.

NACLs can be used optionally to:

- restrict what enters/leaves a subnet at a coarse level

## 4) How it works (beginner → advanced)

### Beginner: stateless means you must allow both directions

Stateless means:

- if inbound is allowed, return outbound is NOT automatically allowed

So you must allow:

- inbound request
- outbound response

This is a common place beginners break things.

### Intermediate: rule order matters

NACL rules have numbers.

Rules are evaluated from lowest number to highest.

First match wins.

### Intermediate: default vs custom NACL behavior

Common pattern:

- default NACL often allows all (account-dependent defaults)
- a new/custom NACL commonly starts with “deny all” until you add rules

Always verify the actual rules.

### Advanced: ephemeral ports are the hidden trap

Many protocols use ephemeral ports for return traffic.

If you block ephemeral port ranges, things break in strange ways.

Security groups being stateful hides this complexity — NACLs do not.

## 5) When to use NACLs vs security groups

Practical guidance:

- Use **security groups** for most application-tier controls
- Use **NACLs** for broad subnet boundary restrictions or guardrails

## 6) Common mistakes beginners make

- Trying to implement fine-grained tier security only with NACLs
- Forgetting return traffic rules (stateless)
- Blocking ephemeral ports accidentally
- Debugging IAM when the problem is networking (or vice versa)

## 7) Interview explanation

"NACLs are stateless subnet-level firewalls with ordered allow/deny rules. I primarily use security groups for instance-level tier controls because they are stateful and easier to manage. I use NACLs as an additional subnet guardrail, for example blocking known bad IP ranges or enforcing coarse inbound/outbound restrictions."

## Summary

- NACLs apply to subnets and are stateless
- Rule order matters
- Use them carefully; security groups are usually the main control

## Checkpoint questions

1) What is the biggest difference between security groups and NACLs?
2) Why do NACLs often break things when beginners first use them?
3) When would you choose to use a NACL in a real environment?
4) What does “first match wins” mean in NACL evaluation?

## Next

Next: [Lesson 11 — EC2 (Compute) Deep Dive](11-ec2.md)
