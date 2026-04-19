---
title: "AWS Fundamentals: 02 - Reference Architecture + Traffic Flow"
render_with_liquid: false
---

# Lesson 02 — AcmeShop Reference Architecture + Traffic Flow

This lesson is your “map”. If you understand this map, every service will make sense.

## 1) What it is

A **reference architecture** is a standard, repeatable design you can reuse.

Our reference architecture is a classic 3-tier style web app:

- Entry: DNS + Load Balancer
- App tier: compute (servers/containers)
- Data tier: relational database
- Storage: object storage for images
- Observability: metrics/logs/alerts

## 2) Why it’s needed

Beginners struggle with AWS because services feel random.

This architecture gives you:

- a consistent traffic path
- clear boundaries (public vs private)
- a reason for each service to exist

## 3) The traffic flow (memorize)

User → Route 53 → ALB → App → RDS → Response

### Beginner version

- User types `www.acmeshop.com`
- DNS points the name to our load balancer
- Load balancer sends the request to an application server
- Application server reads/writes data in the database
- Response returns to the user

### Intermediate version (tiers and networks)

- ALB sits in public subnets (reachable from internet)
- App runs in private subnets (not directly reachable from internet)
- RDS runs in private database subnets (most restricted)

### Advanced version (security boundaries)

- Only ALB security group can talk to app security group
- Only app security group can talk to DB security group
- Outbound internet from private subnets goes through NAT

## 4) The infrastructure layout (VPC-first)

At a high level:

- One VPC
- Two AZs
- Public subnets (ALB, NAT)
- Private app subnets (EC2/EKS)
- Private DB subnets (RDS)

This design gives you availability and reduces public exposure.

## 5) What “public” and “private” really mean

This is a common confusion.

- **Public subnet**: its route table has a route to an Internet Gateway
- **Private subnet**: no direct route to the Internet Gateway

Public vs private is about **routing**, not about security groups.

## 6) The service map (what goes where)

Networking:

- VPC, subnets, route tables, IGW, NAT

Security:

- IAM (who can do what)
- Security Groups + NACLs (network controls)

Compute:

- EC2 / Auto Scaling / EKS

Data:

- RDS

Storage:

- S3

Observability:

- CloudWatch

## 7) Common mistakes beginners make

- Putting app servers in public subnets “so it works faster”
- Making the database public
- Treating EC2 like a permanent pet server instead of a replaceable cattle server
- Not having a clear traffic flow in mind

## 8) Interview explanation

"I use a multi-AZ VPC design with public subnets for the ALB and NAT, private subnets for the application tier, and private DB subnets for RDS. Route 53 provides DNS to the ALB. Security groups restrict traffic between tiers, and NAT provides controlled outbound internet access for private workloads. CloudWatch provides monitoring and alarms."

## Summary

- This course is one consistent architecture
- Public/private is mainly routing design
- Security is layered: IAM + SG + NACL

## Checkpoint questions

1) Say the full traffic flow in one line.
2) Where do ALB, app servers, and RDS live (public/private subnets)? Why?
3) What does NAT do in this design?
4) What are two layers of security we use (not just one)?

## Next

Next: [Lesson 03 — VPC + CIDR (IP Planning)](03-vpc-and-cidr.md)
