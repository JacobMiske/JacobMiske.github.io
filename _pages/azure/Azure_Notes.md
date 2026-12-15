---
layout: page
title: Azure Notes
permalink: /azure_notes
description: My study notes for Azure Fundamentals (AZ-900), written in my own words.
---

These are my own study notes for the Azure Fundamentals (AZ-900) exam. For the official material, use
[Microsoft Learn](https://learn.microsoft.com/training/). Service names change often, so check the docs before
relying on anything here.

#### Core Cloud Services - Azure Architecture and Service Guarentees
Region is a geographical area with at least one datacenter. When a resource is deployed on Azure, the user 
chooses the region where the resource is deployed. Exceptions are some services are only available in some 
regions, such as VM size or storage types. Some global Azure services do not need the user to select a region 
such as Microsoft Entra ID (formerly Azure Active Directory), Traffic Manager, or DNS. Over 54 total regions.

Availability Zones

Each AZ is made up of one or more datacenters with independent systems. If one goes down the other can continue to work.
Availability zones are connected by fiber. Region pairs are identical resources running in two datacenters in the same
geography.

SLA: Service Level Agreement

SLA describe Microsoft's commitment to providing Azure customers with specific performance standards. There are SLAs for
individual products and services. SLAs specify what happens if a product fails to perform a governing SLA specification.

MONTHLY UPTIME PERCENTAGE and SERVICE CREDIT PERCENTAGE

< 99.9 10; < 99 25; < 95 100

#### Core Cloud Services - Manage services with the Azure portal
Tools for use day-to-day with Azure. The Portal (GUI), Powershell and Azure CLI, Cloud Shell, Azure mobile app.

Azure marketplace is where you create new resources.

#### Core Cloud Services - Azure Compute Options
Only procure what you will use. 

##### Essential Azure compute concepts
Azure compute: a on-demand computing service. Four main techniques; VM, containers, 
azure app service, and serverless computing.
##### Explore Azure VMs
Options: total control over OS, ability to run custom software, custom hosting config.
Use: During test and dev, cloud apps, extend datacenter, disaster recovery.
Easy to shift operations to the cloud first as opposed to other options.

You can run single VM for testing. Availability set: logical grouping of two or more VM 
that keep an app running during maintenance.

Azure batch: enables large-scale job scheduling and compute management with scale ability
 to tens, hundreds, or thousands of VMs. Uses: Start a pool of compute VMs. Install apps and stage
 data. Run jobs with many tasks. ID failures. Requeues work. Scales down as work completes.
 
##### Explore Containers in Azure
Azure supports Docker containers in Azure Container Instances (ACI) and Azure Kubernetes
Service (AKS).

#### Explore Azure App Service
Enables to build and host web apps, background jobs, mobile backends, REST APIs.
Auto scaling and high availability. Is a PAAS.

Uses: Web apps, API Apps, WebJobs, Mobile Apps.

##### Explore Serverless Computing in Azure
1. Abstractions of servers

2. Event-driven scale

3. Micro-billing

Two implementations of serverless compute. Azure functions and Azure logic apps.

Azure functions can execute code in almost any language. Azure logic apps designed in a
web-based designer and can execute logic triggered by Azure services without any code.

Function vs Logic App

State: Normally stateless, durable functions provide state. VS Stateful

Development: Code-first (imperative) VS designer-first (declaritive)

Connectivity: Dozen built-in binding types, write code for customs VS large collection of connectors, 


## Azure Data Storage Options
My one-line take on each storage service, and when I'd reach for it.

### Azure SQL Database
- Managed SQL Server in the cloud (PaaS). Microsoft handles patching, backups and upgrades.
- To move an existing on-prem SQL Server: run the Data Migration Assistant first to find problems, fix them, then
  let the Azure Database Migration Service do the move with little downtime.

### Azure Cosmos DB
- NoSQL database that replicates across regions. No fixed schema.
- Good when users all over the world read and write the same data and you need low latency everywhere.

### Azure Blob Storage
- Object storage for anything unstructured: images, video, backups, logs.
- Scales to huge amounts of data and many uploads at once, reachable over HTTP(S) from anywhere.

### Azure Data Lake Storage
- Blob storage plus a hierarchical file system, aimed at big-data analytics.
- Holds structured and unstructured data side by side so analytics tools can run over all of it.

### Azure Files
- Managed file shares you mount over SMB (or NFS). Works from Windows, Linux and macOS, in the cloud or on-prem.
- Handy for "lift and shift" apps that expect a shared drive.

### Azure Queue Storage
- Simple message queue for passing work between parts of an app.
- Uses: build up a backlog of jobs, smooth out traffic spikes, and keep one component's failure from taking down the rest.

### Disk Storage
- Managed disks (SSD or HDD) attached to VMs.

Access tiers for blobs: Hot (used often), Cool (used rarely), Archive (almost never, slow to retrieve, cheapest).

Encryption: data is encrypted at rest by default (Storage Service Encryption). You can also encrypt on the client side
before uploading.

## Azure Networking Options
Topics in this module: virtual networks, load balancing within a region, and routing traffic across regions.

- **Virtual network (VNet):** private network in Azure so VMs and services can talk to each other securely.
- **N-tier apps:** split into a web tier (UI), an app tier (business logic) and a data tier (databases). Keeping the
  tiers loosely coupled makes each one easier to scale and replace.
- **Azure Load Balancer:** spreads TCP/UDP traffic across VMs in one region. Improves availability.
- **Application Gateway:** load balancer for HTTP traffic. Can route by URL path, and can add a web application firewall.
- **Traffic Manager:** DNS-based routing across regions. Sends users to the closest or healthiest endpoint, which cuts
  latency and survives a region outage.

## Security, Responsibility, and Trust in Azure
- Shared responsibility: Microsoft secures the physical datacenters and platform; you secure your data, identities and
  configuration. The split shifts toward Microsoft as you go from IaaS to PaaS to SaaS.
- **Microsoft Defender for Cloud** (formerly Azure Security Center) checks your setup and suggests fixes.

### Identity and access
- **Authentication (AuthN):** proving who you are.
- **Authorization (AuthZ):** deciding what you're allowed to do once you're in.
- Identity service: **Microsoft Entra ID** (formerly Azure AD). Add MFA wherever you can.

### Encryption
- **Symmetric:** one shared key both encrypts and decrypts. Fast.
- **Asymmetric:** a public key and a private key. Used in TLS (HTTPS) and digital signatures.
- Keys and secrets belong in **Azure Key Vault**, not in code.

### Network protection
- Network security groups and Azure Firewall allow or block traffic by IP address, port and protocol.
- Layer defenses: perimeter, network, compute, app, data. If one fails, the next still helps.

### Related: Event Hubs
- Ingests huge streams of events (telemetry, logs, clicks) in real time for downstream processing.

## Governance
Governance matters once you have several teams, several subscriptions, or rules you're required to follow.

- **Azure Policy:** rules about resources themselves. For example: only allow certain regions, require HTTPS on web apps,
  block a VM size. It checks new deployments and flags existing resources that don't comply.
- **RBAC (role-based access control):** rules about people. Who can do what, at what scope (subscription, resource
  group, resource).
- Quick way to tell them apart: RBAC controls *what users can do*; Policy controls *what resources can look like*.
- **Azure Blueprints:** packaged a set of role assignments, policy assignments, ARM templates and resource groups so a
  compliant environment could be stamped out repeatedly. Microsoft is retiring Blueprints; the replacement is
  **Template Specs** plus **Deployment Stacks**.

## Azure Resource Manager (ARM)
The management layer behind every way of working with Azure:

- Azure portal
- Azure PowerShell
- Azure CLI
- ARM and Bicep templates
- Azure SDKs (.NET, Java, Python and others)

## Predict Costs and Optimize Spending for Azure
- Billing is by **meters**: each meter counts one kind of usage, like hours of compute, GB stored or GB transferred out.
- Data transfer is priced by billing **zone**. A billing zone is a group of regions, and has nothing to do with
  Availability Zones.
- Tools: the Pricing Calculator (estimate before you build), the TCO Calculator (compare with on-prem), and Cost
  Management (track and budget once you're running).
