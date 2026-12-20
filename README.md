# Sudipta Patra

**Senior DevOps Engineer · Platform Engineering · Cloud Infrastructure · Reliability & AIOps**

I bring 9+ years in IT across backend engineering, AWS infrastructure and CI/CD. My focus is making application delivery repeatable, infrastructure reviewable and incidents easier to diagnose — from Linux and the network to the service and database.

[Download CV (PDF)](https://ppsudipta.github.io/assets/Sudipta_Patra_DevOps_Engineer_CV.pdf) · [Engineering portfolio](https://ppsudipta.github.io/) · [Interactive labs](https://ppsudipta.github.io/#projects) · [LinkedIn](https://www.linkedin.com/in/ppsudipta/) · [Contact](https://ppsudipta.github.io/#contact) · [ppsudipta@gmail.com](mailto:ppsudipta@gmail.com)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ppsudipta/ppsudipta/main/assets/engineering-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ppsudipta/ppsudipta/main/assets/engineering-light.png">
  <img src="https://raw.githubusercontent.com/ppsudipta/ppsudipta/main/assets/engineering-dark.png" alt="Engineering lifecycle: provision with AWS and Terraform, deliver with Docker and CI/CD, observe metrics and logs, recover with SRE and advisory AIOps.">
</picture>

## Start here

| Engineering case | What you can inspect |
| --- | --- |
| [SentinelOps — AIOps incident intelligence](https://github.com/ppsudipta/sentinelops) | Multivariate anomaly detection, dependency-aware incident ranking and human-approved Kubernetes remediation; synthetic evaluation and local reference implementation. [Portfolio](https://ppsudipta.github.io/#projects) · [![CI](https://github.com/ppsudipta/sentinelops/actions/workflows/sentinelops.yml/badge.svg?branch=main)](https://github.com/ppsudipta/sentinelops/actions/workflows/sentinelops.yml) |
| [Amazon EKS delivery platform](https://github.com/ppsudipta/aws-eks-platform) | Private endpoint policy, independent blue and green deployments, and reversible traffic switching. [Mocked AWS and local Kubernetes checks](https://github.com/ppsudipta/aws-eks-platform/actions/workflows/verify.yml) · [![CI](https://github.com/ppsudipta/aws-eks-platform/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/ppsudipta/aws-eks-platform/actions/workflows/verify.yml) |
| [Platform engineering](https://github.com/ppsudipta/platform-engineering) | Two ready replicas on kind. A separate Compose test injected 33 HTTP failures in 100 requests, followed by 80 successful requests. [Dashboard](https://github.com/ppsudipta/platform-engineering/releases/download/v0.1.0/grafana.png) · [Rollout](https://github.com/ppsudipta/platform-engineering/releases/download/v0.1.0/kubernetes.png) · [Runtime evidence](https://ppsudipta.github.io/#runtime-evidence) · [![CI](https://github.com/ppsudipta/platform-engineering/actions/workflows/platform-lab.yml/badge.svg?branch=main)](https://github.com/ppsudipta/platform-engineering/actions/workflows/platform-lab.yml) |
| [AIOps incident triage](https://github.com/ppsudipta/aiops-incident-triage) | Offline log classification, ranked evidence, input bounds and human-reviewed checks. Optional AWS Lambda/Bedrock configuration; no cloud deployment or paid inference claimed. [Try the browser demo](https://ppsudipta.github.io/#aiops-lab) · [![CI](https://github.com/ppsudipta/aiops-incident-triage/actions/workflows/aiops-lab-tests.yml/badge.svg?branch=main)](https://github.com/ppsudipta/aiops-incident-triage/actions/workflows/aiops-lab-tests.yml) |
| [Release reliability gate](https://github.com/ppsudipta/release-reliability) | Python and real loopback HTTP requests: evaluate a healthy release, reject a synthetic regression, verify recovery. [Release gate evidence](https://ppsudipta.github.io/#lab-release-reliability) · [![CI](https://github.com/ppsudipta/release-reliability/actions/workflows/release-reliability-tests.yml/badge.svg?branch=main)](https://github.com/ppsudipta/release-reliability/actions/workflows/release-reliability-tests.yml) |

**One experiment, three decisions.** The release gate deliberately injects failures into an otherwise-ready candidate:

| Baseline | Candidate | Recovery |
| :---: | :---: | :---: |
| 20/20 requests succeed | 17/20 requests succeed | 20/20 requests succeed |
| Evaluate | Reject | Verify |

These are reproducible synthetic lab results, not production availability or performance metrics. The code, assumptions and limitations are documented.

## Infrastructure and operational foundations

| Repository | Engineering focus |
| --- | --- |
| [aws-network-foundation-terraform](https://github.com/ppsudipta/aws-network-foundation-terraform) | Multi-AZ VPC, subnet segmentation, restricted ingress, routing and Terraform validation · [![CI](https://github.com/ppsudipta/aws-network-foundation-terraform/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/ppsudipta/aws-network-foundation-terraform/actions/workflows/validate.yml) |
| [kubernetes-workload-resilience](https://github.com/ppsudipta/kubernetes-workload-resilience) | Deployment rollouts, probes, resource requests, non-root workloads, disruption budget and autoscaling · [![CI](https://github.com/ppsudipta/kubernetes-workload-resilience/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/ppsudipta/kubernetes-workload-resilience/actions/workflows/validate.yml) |
| [ansible-linux-baseline](https://github.com/ppsudipta/ansible-linux-baseline) | Idempotent Linux configuration and Bash health checks |
| [docker-laravel-mysql-cicd](https://github.com/ppsudipta/docker-laravel-mysql-cicd) | Multi-service runtime, health-aware startup and CI validation · [![CI](https://github.com/ppsudipta/docker-laravel-mysql-cicd/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/ppsudipta/docker-laravel-mysql-cicd/actions/workflows/validate.yml) |
| [mysql-backup-triage-toolkit](https://github.com/ppsudipta/mysql-backup-triage-toolkit) | Retention-managed backups and database incident diagnosis |

These repositories are independent technical labs. They complement, rather than substitute for, professional production experience.

## Professional engineering experience

**WL Digital — DevOps Engineer (2026)**  
Infrastructure and CI/CD responsibilities for Tixstock and TX Trade: AWS VPC, EC2, RDS and IAM, Terraform, Ansible/Bash, Docker and GitLab CI/CD.

**i-Serve Malaysia — Senior PHP Developer (2019–2025)**  
Laravel REST APIs and payment workflows for ZAPP Wallet, Pay4U and UPayMe, with MySQL design, AWS infrastructure and release automation responsibilities.

Earlier backend engineering work includes API integrations, application delivery and relational data design. See the [career timeline](https://ppsudipta.github.io/#experience) for the full history.

## Engineering articles

- [Release gates and safe rollback](https://ppsudipta.github.io/notes/release-gates.html)
- [Observability before rollback](https://ppsudipta.github.io/notes/observe-before-rollback.html)
- [ML release contracts](https://ppsudipta.github.io/notes/ml-release-contract.html)

## Technical toolchain

| Domain | Technologies and practices |
| --- | --- |
| Cloud & infrastructure | AWS, Linux, networking, Terraform, Ansible, Bash |
| Delivery | Docker, Git, GitLab CI/CD, GitHub Actions |
| Platform & reliability labs | Kubernetes, rollout and recovery checks, SRE, Prometheus/Grafana configuration, GitOps |
| AI infrastructure labs | Python, AIOps log triage, model versioning and evaluation, LLMOps advisory contracts, optional Bedrock/Lambda design |
| Application engineering | PHP, Laravel, REST APIs, MySQL, database performance |

## Additional work

- [EMI processing system](https://github.com/ppsudipta/emi) — Laravel technical assignment demonstrating repository/service separation and payment schedule calculation.
- [Role-based content approval](https://github.com/ppsudipta/role-based-content-approval) — REST APIs, policy-based authorization and activity logging.
- [DevOps practice journal](https://github.com/ppsudipta/Nov2026_164_Pathnex) — ongoing hands-on exercises in Terraform, Kubernetes, Ansible, shell scripting and CI/CD.

## Let's discuss engineering work

Open to Senior DevOps, Platform Engineering and Site Reliability Engineering opportunities. I am particularly interested in teams where application delivery, infrastructure automation and reliability are closely connected.

[Portfolio and contact](https://ppsudipta.github.io/#contact) · [LinkedIn](https://www.linkedin.com/in/ppsudipta/)
