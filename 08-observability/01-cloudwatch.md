---
title: "08.01 - CloudWatch"
render_with_liquid: false
---

# 08.01 — CloudWatch (Metrics, Logs, Alarms)

## 1) What CloudWatch is

**CloudWatch** is AWS’s primary observability platform.

It provides:

- metrics
- logs
- alarms
- dashboards

CloudWatch is not just “nice to have.” It’s how you know whether your system is healthy.

## 2) Why CloudWatch is needed (production reality)

If you can’t measure it, you can’t operate it.

CloudWatch helps you:

- detect outages quickly
- detect performance degradation before customers complain
- understand scaling and capacity behavior
- debug incidents with logs + metrics together

## 3) Where CloudWatch fits in AcmeShop

You should monitor multiple layers:

- **Traffic layer** (ALB): request rate, latency, errors
- **App layer** (EC2/EKS): CPU, memory, error logs
- **Database layer** (RDS): connections, latency, storage

The goal is end-to-end visibility: “user experience” and “root cause signals.”

## 4) Core CloudWatch concepts

### Metrics

Time-series numbers (examples: CPU utilization, request count).

Many AWS services emit metrics automatically.

Metrics are grouped by:

- namespace
- dimensions (labels that slice the metric, like LoadBalancer or TargetGroup)

### Logs

Logs are event records:

- application logs
- system logs
- access logs

CloudWatch logs are organized into:

- log groups
- log streams

### Alarms

Alarms watch a metric and trigger when:

- the metric crosses a threshold
- or anomaly detection considers it abnormal

Good alarms are actionable.

## 5) CloudWatch Logs Insights (high leverage)

**Logs Insights** lets you query logs (very useful during incidents).

What it’s good for:

- “show me all 5xx responses in the last 15 minutes”
- “what error messages spiked after deploy?”
- “which endpoint is slowest?”

## 6) Getting the right logs and metrics

### EC2 metrics vs application metrics

Some instance-level signals (like CPU) are easy.

But important production signals often require extra work:

- memory usage
- disk usage
- application-level latency/error rate

You usually need an agent/log shipping strategy for deeper visibility.

### Log retention

Retention is a cost and compliance control.

Without a retention policy:

- logs accumulate forever
- cost can surprise you

## 7) Alarm strategy (how to avoid alarm noise)

If you alarm on everything, you alarm on nothing.

Good alarm categories:

- availability: ALB 5xx spikes, no healthy targets
- performance: latency over threshold
- capacity: DB storage low, connection count high

Try to ensure each alarm has:

- an owner
- a clear runbook action

## 8) Common mistakes

- no alarm strategy (discover issues from customers)
- infinite log retention
- only monitoring infrastructure and ignoring app-level signals
- alerting on noisy metrics without context (constant false alarms)

## Summary

- CloudWatch = metrics + logs + alarms + dashboards
- Observability requires signals at traffic/app/db layers
- Logs Insights + a sane alarm strategy are high leverage

## Checkpoint questions

1) What’s the difference between a metric and a log?
2) Why can “infinite log retention” be a problem?
3) Name 5 signals you should monitor for AcmeShop.
4) What does “actionable alarm” mean?
5) What kinds of signals usually require an agent or app instrumentation?

## Hands-on (optional)

1) Pick 3 alarms you would configure first for AcmeShop and explain why.
2) Write a simple incident query you’d run in Logs Insights (in English).
3) Define a log retention policy for dev vs prod.

## Next

Next: [08.02 — CloudTrail and Auditing](02-cloudtrail-and-auditing.md)
