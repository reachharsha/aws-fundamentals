---
title: "07.02 - Route 53 (DNS)"
render_with_liquid: false
---

# 07.02 — Route 53 (DNS)

Route 53 feels simple (“map a name to a thing”), but DNS behavior is one of the most common sources of production confusion. This lesson goes deep enough that you can reason about DNS under pressure.

## 1) What Route 53 is (and what DNS is)

**Route 53** is AWS’s DNS service.

DNS (Domain Name System) answers questions like:

- What is the address for `www.acmeshop.com`?

DNS does *not* “host your website.” It gives clients the information needed to reach your entry point (ALB, CloudFront, IPs, etc.).

## 2) DNS mental model (must understand)

DNS has roles:

- **Stub resolver**: your laptop/phone’s basic DNS client
- **Recursive resolver**: the DNS server that does the work (ISP, corporate DNS, public resolvers)
- **Authoritative name servers**: the servers that “own” a domain and give the final answer

Key point:

- Route 53 hosted zones make Route 53 authoritative for your domain.

## 3) How DNS resolution works (step-by-step)

When a user visits `www.acmeshop.com`:

1) Browser asks the OS resolver for `www.acmeshop.com`
2) OS asks a **recursive resolver** (configured via network settings)
3) If not cached, the recursive resolver finds the answer by walking DNS delegation:
	- Root → TLD (like `.com`) → authoritative servers for `acmeshop.com`
4) The recursive resolver caches the answer for the TTL
5) The client uses the answer to connect (often to your ALB)

Important misconception:

- “DNS propagation” is mostly **caching**. The authoritative servers update quickly; caches expire on their own schedule.

## 4) Domain registration vs DNS hosting (don’t mix these)

Two separate things:

- **Registrar**: where a domain is registered (the domain “ownership” side)
- **DNS hosting**: where DNS records are served from (authoritative servers)

You can:

- register a domain with any registrar
- host DNS in Route 53

The glue is **delegation** (name server records at the registrar).

## 5) Hosted zones (the heart of Route 53)

Route 53 stores DNS records inside a **hosted zone**.

Types:

- **Public hosted zone**: answers DNS queries from the internet
- **Private hosted zone**: answers DNS queries only from inside associated VPCs

When you create a public hosted zone, Route 53 provides authoritative name servers.

To make Route 53 live for your domain, you update your registrar to use those Route 53 name servers.

### SOA and NS records (authoritative metadata)

Every hosted zone contains important records like:

- **NS**: tells the world “these name servers are authoritative”
- **SOA**: start-of-authority metadata for the zone

You don’t usually change these manually, but you must understand them when debugging.

## 6) Record types you should know (and when to use them)

### A / AAAA

- **A**: name → IPv4 address
- **AAAA**: name → IPv6 address

Use when you have fixed IPs.

### CNAME

Aliases one hostname to another hostname:

- `api.acmeshop.com` → `acmeshop-api.example.net`

Important DNS rule:

- You cannot put a CNAME at the zone apex (root) like `acmeshop.com`.

### Alias (Route 53 feature)

Route 53 supports an **alias** record (Route 53-specific) that can point your name to some AWS resources.

Why alias matters:

- it can be used at the zone apex (`acmeshop.com`)
- it helps you point to AWS-managed endpoints (like ALB) without manually managing IPs

For AcmeShop:

- `www.acmeshop.com` → alias to the ALB
- optionally `acmeshop.com` → alias to the ALB (root domain)

### TXT

Used for verification and some email/security controls.

### MX

Mail routing (email). You might not use it for AcmeShop, but you’ll see it for real domains.

### CAA

Restricts which certificate authorities can issue certs for your domain.

## 7) TTL and caching (this explains “it still points to the old thing”)

TTL is “time to live.” It’s how long resolvers are allowed to cache an answer.

What TTL really means:

- If you set TTL to 1 hour, some clients may continue using the cached answer for up to ~1 hour.

Important details:

- lowering TTL helps migrations *if you do it before the change*
- caches exist at many layers (browser, OS, recursive resolvers)

Practical truth:

- DNS changes are not instant because caches are doing their job.

## 8) Health checks (DNS can participate in availability)

Route 53 can run health checks and use them with certain routing policies.

Key expectation setting:

- DNS failover is not instantaneous
- caching and TTL affect response time to failures

We go deeper in the routing policies lesson.

## 9) Public vs private DNS in AcmeShop

Public names:

- `www.acmeshop.com` → public ALB

Private/internal names:

- `db.internal.acmeshop.com` → private DB endpoint (only inside VPC)

This is “split-horizon” DNS:

- different answers depending on where the query originates

We’ll go deep on private DNS and Route 53 Resolver in the next lesson.

## 10) Troubleshooting DNS (real workflow)

When DNS “looks wrong,” debug in this order:

1) Are you in the right hosted zone (public vs private)?
2) Is delegation correct (registrar NS records match Route 53 NS records)?
3) Are you looking at cached answers (TTL)?
4) Are there multiple records / routing policies returning different answers?

Useful CLI tools:

- `dig` and `nslookup`
- `dig +trace` to see delegation walking

## 11) Security and change control

DNS is high-impact.

Best practices:

- restrict who can change Route 53 records (least privilege IAM)
- enable auditing and review changes in CloudTrail
- keep critical zones protected by process (change management)

## Summary

- Route 53 makes AWS authoritative for your domain via hosted zones
- DNS resolution involves recursive resolvers and caches (TTL is everything)
- Alias records are the practical way to point domains to AWS resources like ALB
- Public and private hosted zones enable split-horizon DNS

## Checkpoint questions

1) Walk through DNS resolution from browser → authoritative name server.
2) What’s the difference between a registrar and DNS hosting?
3) Why can’t a CNAME be used at the zone apex, and what should you use instead in AWS?
4) What does TTL actually control, and why does it cause “DNS propagation delays”?
5) Public vs private hosted zone — give an example of each in AcmeShop.
6) List 5 DNS record types and what each is used for.
7) If users still reach the old ALB after you changed the record, what are 3 likely reasons?

## Hands-on (optional)

1) Sketch a Route 53 hosted zone for `acmeshop.com` with:
	- `acmeshop.com` → ALB (alias)
	- `www.acmeshop.com` → ALB (alias)
	- `api.acmeshop.com` → ALB (alias)
2) Decide a TTL strategy for a blue/green migration.

## Next

Next: [07.03 — Route 53 Routing Policies (Deep Dive)](03-route53-routing-policies.md)
