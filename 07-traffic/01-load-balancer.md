---
title: "07.01 - Load Balancers (ALB)"
render_with_liquid: false
---

# 07.01 — Load Balancers (ALB)

Load balancers are one of the most practical “production” services in AWS because they connect users to your application in a safe, scalable, and observable way.

## 1) What a load balancer actually does

At a high level, a load balancer:

- provides a stable entry point (DNS name)
- receives client requests
- forwards requests to healthy targets (instances, IPs, containers)
- removes unhealthy targets via health checks

This gives you **availability** (no single server) and **scalability** (add/remove targets).

## 2) Layer 4 vs Layer 7 (why ALB exists)

Think in OSI terms:

- **Layer 4 (transport)**: TCP/UDP. The load balancer sees ports, not HTTP paths.
- **Layer 7 (application)**: HTTP/HTTPS. The load balancer understands hosts, paths, headers.

Why you care:

- If you need path-based routing (`/api` vs `/`) or host-based routing (`api.acmeshop.com` vs `www.acmeshop.com`), you want an L7 load balancer.

## 3) AWS load balancer families (choose correctly)

AWS has multiple types:

- **ALB (Application Load Balancer)**: HTTP/HTTPS, L7 routing, the default for web apps.
- **NLB (Network Load Balancer)**: very high performance, L4, good for TCP/UDP-style traffic.
- **GWLB (Gateway Load Balancer)**: advanced, used to insert network appliances (firewalls/inspection).

For AcmeShop web traffic, we default to **ALB**.

## 4) Where ALB fits in AcmeShop

Traffic flow:

User → Route 53 → **ALB** → app targets (ASG/EKS) → RDS

Network placement:

- ALB is placed in **public subnets across multiple AZs**
- app targets live in **private subnets**

Why this is good architecture:

- only ALB is internet-facing
- app servers remain private (smaller attack surface)

## 5) ALB building blocks (must know)

### Listener

A listener defines:

- protocol (HTTP/HTTPS)
- port (80/443)

Common setup:

- 80 redirects to 443
- 443 terminates TLS

### Rules

Rules decide where traffic goes.

ALB can route by:

- host (example: `api.acmeshop.com`)
- path (example: `/checkout/*`)
- headers (advanced)

### Target groups

A target group is a set of backends.

You can register targets by:

- instance
- IP address

The core idea:

- ALB sends traffic only to healthy targets in the group.

### Health checks

Health checks are how ALB decides “who gets traffic.”

Important details:

- pick a dedicated health path (example: `/health`)
- ensure the app responds fast and reliably
- treat health checks as part of your API contract

## 6) TLS/HTTPS (security baseline)

In production, assume:

- HTTPS is required

ALB commonly terminates TLS:

- client → HTTPS → ALB
- ALB → HTTP/HTTPS → targets (your choice)

If targets use HTTP behind the ALB:

- make sure the target subnets are private
- enforce that only the ALB SG can reach the app port

## 7) Scaling and deployments (operational reality)

### Auto Scaling integration

Your app tier is typically an ASG.

ALB health checks ensure:

- bad instances are removed
- new instances receive traffic only after becoming healthy

### Connection draining / deregistration delay

When instances are removed during scaling or deployments, you want in-flight requests to finish.

This is why graceful deregistration matters.

### Sticky sessions (use carefully)

ALB can keep a client pinned to a target.

Use only if you must.

Better design:

- keep app tier stateless
- store session state in a shared store (DB/cache)

## 8) Observability and debugging

You should know where to look when something is broken:

- ALB target health (are targets healthy?)
- ALB metrics (request count, 4xx/5xx)
- app logs (did the request reach the app?)
- security groups (does ALB SG allow egress to app SG?)
- routing rules (is `/api` going to the correct target group?)

Typical symptom mapping:

- **targets unhealthy** → health check path/port/SGs are wrong
- **502/504** → app not responding, timeouts, wrong port
- **403** → WAF or app-level auth, sometimes misrouted traffic

## 9) Common mistakes (and how to think)

- Wrong health check path (everything unhealthy)
- Putting app servers in public subnets “because it works”
- Opening app port to the internet instead of restricting to ALB SG
- No HTTPS / no redirect from 80 → 443
- Assuming DNS is load balancing (it isn’t; ALB is)

## Summary

- ALB is the standard L7 entry point for web apps in AWS
- It provides health-based routing, scaling, and safer architecture
- Good designs keep ALB public and app targets private

## Checkpoint questions

1) What’s the difference between L4 and L7 load balancing?
2) Why do we put ALB in public subnets but app servers in private subnets?
3) What is a target group and how does it relate to health checks?
4) Name 3 common causes of “targets unhealthy”.
5) When would sticky sessions be a bad idea?

## Hands-on (optional)

1) Design a `/health` endpoint for AcmeShop. What should it check (DB connectivity or not)? Why?
2) Sketch ALB rules for:
	- `www.acmeshop.com` → web target group
	- `api.acmeshop.com` → API target group

## Next

Next: [07.02 — Route 53 (DNS)](02-route53.md)
