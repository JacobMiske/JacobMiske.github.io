---
layout: page
title: AWS Solutions Architect Associate Practice Questions
permalink: /aws_arch_associate_questions
description: Original practice questions for the AWS Certified Solutions Architect – Associate exam, grouped by the four SAA-C03 domains, with answers and explanations.
---

I wrote these questions myself to drill the main ideas behind the AWS Certified Solutions Architect – Associate
exam. They are not official AWS questions. They're grouped by the four domains in the current (SAA-C03)
[exam guide](https://docs.aws.amazon.com/aws-certification/latest/examguides/solutions-architect-associate-03.html):
secure architectures (30%), resilient architectures (26%), high-performing architectures (24%) and cost-optimized
architectures (20%). My study notes are on the [AWS Notes](/aws_notes.html) page.

## Domain 1: Design Secure Architectures

### Question 1.1

An application on an EC2 instance needs to read objects from one S3 bucket. What is the most secure way to give it
access?

- A: Store an IAM user's access key in the application's config file
- B: Attach an IAM role to the instance with a policy allowing read access to that bucket
- C: Make the bucket public and restrict access by IP address
- D: Put the access key in the instance's user data script

<details markdown="1">
<summary>Answer</summary>

**B.** An IAM role (through an instance profile) gives the instance temporary credentials that rotate automatically,
and the policy can be scoped to just that bucket (least privilege). Long-lived keys in files or user data (A, D) can
leak, and a public bucket (C) exposes the data.
</details>

### Question 1.2

Instances in a private subnet need to download operating system updates from the internet, but nothing on the
internet should be able to open connections to them. What should you add?

- A: An internet gateway attached to the private subnet's route table
- B: A NAT gateway in a public subnet, with the private subnet's default route pointing to it
- C: Elastic IP addresses on each private instance
- D: A VPC peering connection

<details markdown="1">
<summary>Answer</summary>

**B.** A NAT gateway allows outbound connections from private instances and returns the replies, but it doesn't
accept connections that start from the internet. Routing a subnet to an internet gateway (A) or giving instances
public IPs (C) would make them reachable from the internet. Peering (D) connects VPCs, not the internet.
</details>

### Question 1.3

A compliance team requires S3 data to be encrypted at rest with keys the company controls, with key use recorded in
an audit log. Which option fits best?

- A: SSE-S3 (S3-managed keys)
- B: SSE-KMS with a customer managed key
- C: No encryption, with bucket versioning turned on
- D: Encrypting the data only in transit with HTTPS

<details markdown="1">
<summary>Answer</summary>

**B.** With a customer managed KMS key, the company controls the key policy and rotation, and each use of the key is
recorded in CloudTrail. SSE-S3 (A) encrypts data, but AWS manages the keys. Versioning (C) and HTTPS (D) don't encrypt
data at rest.
</details>

### Question 1.4

After a security incident, you need to find out which IAM user deleted a security group yesterday. Which service
records this?

- A: Amazon CloudWatch metrics
- B: AWS CloudTrail
- C: VPC Flow Logs
- D: AWS Config rules

<details markdown="1">
<summary>Answer</summary>

**B.** CloudTrail records API calls, including who made them, when, and from where. Flow Logs (C) record network
traffic, not API actions. Config (D) tracks how resource configuration changes over time and can show that the group
disappeared, but CloudTrail is what identifies the caller.
</details>

## Domain 2: Design Resilient Architectures

### Question 2.1

A web tier accepts orders faster than the back-end workers can process them during sales. Orders must not be lost if a
worker crashes. Which service best decouples the two tiers?

- A: Amazon SQS
- B: Amazon Route 53
- C: AWS CloudFormation
- D: Amazon EBS

<details markdown="1">
<summary>Answer</summary>

**A.** An SQS queue buffers orders so the web tier and the workers can scale independently. A message that a worker
fails to finish becomes visible again after the visibility timeout, so another worker can retry it. The other
services don't pass messages between tiers.
</details>

### Question 2.2

A production MySQL database on Amazon RDS must keep running if its Availability Zone fails, with automatic failover
and no data loss. What should you enable?

- A: A read replica in the same AZ
- B: Multi-AZ deployment
- C: Daily automated snapshots only
- D: A larger instance class

<details markdown="1">
<summary>Answer</summary>

**B.** Multi-AZ keeps a synchronously replicated standby in another AZ and fails over to it automatically.
Snapshots (C) allow a restore, but not automatic failover, and you can lose data written since the last snapshot. A
read replica in the same AZ (A) doesn't survive that AZ failing. A larger instance (D) doesn't add redundancy.
</details>

### Question 2.3

A service needs **6** instances to handle peak load and must keep full capacity if any one Availability Zone fails.
The region has three AZs. What is the smallest total number of instances that meets the requirement?

- A: 6 instances in one AZ
- B: 9 instances, 3 in each of three AZs
- C: 12 instances, 6 in each of two AZs
- D: 18 instances, 6 in each of three AZs

<details markdown="1">
<summary>Answer</summary>

**B.** Spread across three AZs, losing one AZ removes a third of the fleet: 9 − 3 = 6, which still meets the
requirement. Two AZs (C) also work, but they need 12 instances because losing one AZ removes half. One AZ (A) doesn't
survive the failure at all, and D is more than necessary.
</details>

### Question 2.4

Several Linux EC2 instances in different Availability Zones need to read and write the same files at the same time.
Which storage service fits?

- A: Amazon EBS gp3 volume
- B: EC2 instance store
- C: Amazon EFS
- D: Amazon S3 Glacier Deep Archive

<details markdown="1">
<summary>Answer</summary>

**C.** EFS is a managed NFS file system that many instances in multiple AZs can mount at once. A standard EBS volume
(A) attaches to instances in a single AZ, instance store (B) is local and ephemeral, and Glacier (D) is archival
object storage.
</details>

## Domain 3: Design High-Performing Architectures

### Question 3.1

A company serves images and videos from S3 to users around the world, and users far from the bucket's region see
slow load times. What is the best fix?

- A: Put Amazon CloudFront in front of the bucket
- B: Move the bucket to a larger storage class
- C: Serve the files from a single larger EC2 instance
- D: Turn on S3 versioning

<details markdown="1">
<summary>Answer</summary>

**A.** CloudFront caches content at edge locations near users, which cuts latency and offloads the origin. Storage
classes (B) change cost and durability trade-offs, not distance to users. One EC2 instance (C) is still in one
region, and versioning (D) has nothing to do with speed.
</details>

### Question 3.2

An RDS database is overloaded by the same product-catalog queries repeated thousands of times a minute, and the data
changes only a few times a day. What reduces the database load most directly?

- A: Add an Amazon ElastiCache layer and cache the query results
- B: Switch the storage from gp3 to magnetic volumes
- C: Turn off automated backups
- D: Move the database to a private subnet

<details markdown="1">
<summary>Answer</summary>

**A.** For hot, rarely changing data, an in-memory cache answers repeated reads in microseconds without touching the
database. Read replicas would also help, but caching is the better fit for identical repeated queries. B makes
performance worse, C removes protection, and D is about security, not load.
</details>

### Question 3.3

Where can you find the output of `print` statements from an AWS Lambda function?

- A: By connecting to the Lambda host over SSH
- B: In Amazon CloudWatch Logs
- C: Lambda discards standard output
- D: In an automatically created S3 bucket

<details markdown="1">
<summary>Answer</summary>

**B.** Lambda sends standard output and errors to a CloudWatch Logs log group for the function, as long as its
execution role has permission to write logs. You can't SSH into Lambda's managed hosts.
</details>

## Domain 4: Design Cost-Optimized Architectures

### Question 4.1

A nightly batch job processes image files. It can be stopped and restarted without harm, and it isn't urgent. Which
EC2 purchasing option is cheapest?

- A: On-Demand Instances
- B: Spot Instances
- C: Dedicated Hosts
- D: A 3-year All Upfront Reserved Instance

<details markdown="1">
<summary>Answer</summary>

**B.** Spot Instances use spare capacity at a large discount and suit interruption-tolerant, flexible work. Reserved
capacity (D) only pays off for steady, always-on use. Dedicated Hosts (C) cost more and exist for licensing or
compliance needs.
</details>

### Question 4.2

A database server will run around the clock for at least three years with a stable instance size. How do you lower
its compute cost?

- A: Use Spot Instances
- B: Buy a 3-year Savings Plan or Reserved Instance
- C: Stop and start it every hour
- D: Move it to a Dedicated Host

<details markdown="1">
<summary>Answer</summary>

**B.** Committing to steady usage for one or three years earns a large discount over On-Demand. Spot (A) can be
interrupted, which is risky for a database, and C would break the service.
</details>

### Question 4.3

Compliance records must be kept for seven years. They're almost never read, and a retrieval time of up to 12 hours is
acceptable. Which S3 storage class costs least?

- A: S3 Standard
- B: S3 Standard-Infrequent Access
- C: S3 Glacier Deep Archive
- D: S3 Express One Zone

<details markdown="1">
<summary>Answer</summary>

**C.** Glacier Deep Archive has the lowest storage price, and its standard retrievals finish within 12 hours, which
fits long-term records that are rarely read. Standard-IA (B) offers millisecond access you don't need, at a higher
storage price. Express One Zone (D) is built for high-performance access, not archives.
</details>

---

[← AWS Notes](/aws_notes.html)
