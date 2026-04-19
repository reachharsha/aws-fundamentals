---
title: "AWS Fundamentals: 19 - CloudWatch (Observability)"
render_with_liquid: false
---

# Lesson 19 — CloudWatch (Metrics, Logs, Alarms) Deep Dive

## 1) What it is

**CloudWatch** is AWS’s core observability service.

It provides:

- **Metrics** (numbers over time)
- **Logs** (events/text)
- **Alarms** (notify/trigger actions)
- **Dashboards** (visualize)

## 2) Why it’s needed

If you can’t see your system, you can’t operate it.

CloudWatch helps you answer:

- Is the system healthy?
- Did error rate increase?
- Is latency getting worse?
- Do we need to scale?

## 3) Where it fits in AcmeShop

CloudWatch touches every tier:

- ALB: request count, latency, 4xx/5xx
- EC2: CPU, network (and memory via agent)
- RDS: connections, CPU, storage, read/write latency

## 4) Metrics vs logs (beginner)

### Metrics

Metrics are numeric signals (CPU %, request count, latency).

### Logs

Logs are detailed events (application errors, access logs, stack traces).

Rule of thumb:

- metrics tell you something is wrong
- logs help you find why

## 5) Alarms (intermediate → advanced)

### Intermediate: basic alarms

An alarm triggers when a metric crosses a threshold.

Examples:

- ALB 5xx errors > threshold
- RDS free storage < threshold

### Advanced: alarms can trigger actions

Alarms can:

- notify humans
- trigger scaling policies

This connects observability to automation.

### Advanced: anomaly detection

Some workloads don’t have fixed thresholds.

Anomaly detection can learn a baseline and alert on abnormal behavior.

## 6) Logging strategy (advanced practical)

You should decide:

- what logs to collect (app logs, system logs)
- retention period
- how to search them

CloudWatch Logs Insights helps query logs quickly.

## 7) Related services (know the difference)

CloudWatch is not the only “logging” service.

Important related concepts:

- **CloudTrail**: records AWS API calls (audit)
- **AWS Config**: tracks configuration changes (governance)

You should know these exist, but CloudWatch is the main runtime observability tool.

## 8) Common mistakes beginners make

- Monitoring only CPU and ignoring app error rates/latency
- Having metrics but no alarms (nobody gets notified)
- Not setting log retention (cost and compliance issues)
- No dashboards, so every incident starts from zero

## 9) Interview explanation

"CloudWatch provides metrics, logs, alarms, and dashboards. I monitor ALB error rates and latency, EC2 and RDS key metrics, centralize application logs, and create alarms for availability and performance issues. I also connect alarms to Auto Scaling policies when appropriate so the system can respond automatically to load changes."

## Summary

- CloudWatch is the primary observability tool
- Metrics + logs + alarms enable reliable operations
- Alarms can trigger scaling and notify humans

## Checkpoint questions

1) What’s the difference between a metric and a log?
2) Name 3 CloudWatch metrics you would monitor for AcmeShop.
3) Give one example of a good alarm for the ALB.
4) Why is log retention important?
5) What is CloudTrail and how is it different from CloudWatch?

## Next

Next: [Lesson 20 — HA / FT / Scaling Capstone](20-ha-ft-scaling.md)
