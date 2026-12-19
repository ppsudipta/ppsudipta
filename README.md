# Sudipta Patra

**Senior DevOps Engineer · Platform Engineering · Cloud Infrastructure · Reliability & AIOps**

I bring 9+ years in IT across backend engineering, AWS infrastructure and CI/CD. My focus is making application delivery repeatable, infrastructure reviewable and incidents easier to diagnose — from Linux and the network to the service and database.

[Engineering portfolio](https://ppsudipta.github.io/) · [Engineering projects](https://ppsudipta.github.io/#projects) · [LinkedIn](https://www.linkedin.com/in/ppsudipta/) · [Contact](https://ppsudipta.github.io/#contact)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ppsudipta/ppsudipta/main/assets/engineering-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ppsudipta/ppsudipta/main/assets/engineering-light.png">
  <img src="https://raw.githubusercontent.com/ppsudipta/ppsudipta/main/assets/engineering-dark.png" alt="Engineering lifecycle: provision with AWS and Terraform, deliver with Docker and CI/CD, observe metrics and logs, recover with SRE and advisory AIOps.">
</picture>

## Start here

| Engineering case | What you can inspect |
| --- | --- |
| [SentinelOps — ML-powered incident intelligence](https://github.com/ppsudipta/ppsudipta.github.io/pull/20) | Isolation Forest, dependency-aware root hypotheses, durable approvals, audited Kubernetes remediation and synthetic benchmark. |
| [Release reliability gate](https://github.com/ppsudipta/ppsudipta.github.io/tree/main/projects/06-release-reliability-lab) | Python and real loopback HTTP requests: evaluate a healthy release, reject a synthetic regression, verify recovery. [CI runs](https://github.com/ppsudipta/ppsudipta.github.io/actions/workflows/release-reliability-tests.yml) |
| [AIOps incident triage](https://github.com/ppsudipta/ppsudipta.github.io/tree/main/projects/05-aiops-incident-triage) | Offline log classification, ranked evidence, input bounds and human-reviewed checks. Optional AWS Lambda/Bedrock configuration; no cloud deployment or paid inference claimed. [Explore incident intelligence](https://ppsudipta.github.io/#aiops-lab) |
| [DevSecOps platform — implementation and review](https://github.com/ppsudipta/ppsudipta.github.io/pull/19) | Python service, versioned ML artifact, evaluation gate, container and Kubernetes configurations, GitOps and Prometheus/Grafana. Review includes CI security findings; it is not a production deployment. |

**One experiment, three decisions.** The release gate deliberately injects failures into an otherwise-ready candidate:

| Baseline | Candidate | Recovery |
| :---: | :---: | :---: |
| 20/20 requests succeed | 17/20 requests succeed | 20/20 requests succeed |
| Evaluate | Reject | Verify |

These are reproducible synthetic lab results, not production availability or performance metrics. The code, assumptions and limitations are documented.

## Infrastructure and operational foundations

| Repository | Engineering focus |
| --- | --- |
| [AWS Network Foundation](https://github.com/ppsudipta/aws-vpc-terraform-demo) | Multi-AZ segmentation, restricted ingress, optional S3 endpoint and flow logs, plan tests. [Hardening review](https://github.com/ppsudipta/aws-vpc-terraform-demo/pull/2) |
| [Kubernetes Workload Resilience](https://github.com/ppsudipta/k8s-workload-resilience-demo) | Non-root workloads, disruption budget, network policy, HPA and recovery verification. [Hardening review](https://github.com/ppsudipta/k8s-workload-resilience-demo/pull/2) |
| [Linux Fleet Automation](https://github.com/ppsudipta/ansible-linux-baseline) | OS-aware configuration, staged convergence and CI checks. [Hardening review](https://github.com/ppsudipta/ansible-linux-baseline/pull/2) |
| [Containerized PHP Delivery](https://github.com/ppsudipta/docker-laravel-mysql-cicd) | Private database network, credentials, health checks and outage/recovery tests. [Hardening review](https://github.com/ppsudipta/docker-laravel-mysql-cicd/pull/2) |
| [MySQL Recovery Toolkit](https://github.com/ppsudipta/mysql-backup-triage-toolkit) | Atomic backups, checksum verification, retention and restore integration. [Hardening review](https://github.com/ppsudipta/mysql-backup-triage-toolkit/pull/2) |

These repositories are independent production-oriented engineering implementations, supported by source, quality gates and documented operations. They complement documented professional experience; deployment readiness is assessed per release.

## Professional engineering experience

**WL Digital — DevOps Engineer (2026)**  
Infrastructure and CI/CD responsibilities for Tixstock and TX Trade: AWS VPC, EC2, RDS and IAM, Terraform, Ansible/Bash, Docker and GitLab CI/CD.

**i-Serve Malaysia — Senior PHP Developer (2019–2025)**  
Laravel REST APIs and payment workflows for ZAPP Wallet, Pay4U and UPayMe, with MySQL design, AWS infrastructure and release automation responsibilities.

Earlier backend engineering work includes API integrations, application delivery and relational data design. See the [career timeline](https://ppsudipta.github.io/#experience) for the full history.

## Technical toolchain

| Domain | Technologies and practices |
| --- | --- |
| Cloud & infrastructure | AWS, Linux, networking, Terraform, Ansible, Bash |
| Delivery | Docker, Git, GitLab CI/CD, GitHub Actions |
| Platform & reliability | Kubernetes, rollout and recovery checks, SRE, Prometheus/Grafana configuration, GitOps |
| AI infrastructure | Python, AIOps log triage, model versioning and evaluation, LLMOps advisory contracts, optional Bedrock/Lambda design |
| Application engineering | PHP, Laravel, REST APIs, MySQL, database performance |

## Additional work

- [EMI processing system](https://github.com/ppsudipta/emi) — Laravel technical assignment demonstrating repository/service separation and payment schedule calculation.
- [Role-based content approval](https://github.com/ppsudipta/role-based-content-approval) — REST APIs, policy-based authorization and activity logging.
- [DevOps practice journal](https://github.com/ppsudipta/Nov2026_164_Pathnex) — ongoing hands-on exercises in Terraform, Kubernetes, Ansible, shell scripting and CI/CD.

## Let's discuss engineering work

Open to Senior DevOps, Platform Engineering and Site Reliability Engineering opportunities. I am particularly interested in teams where application delivery, infrastructure automation and reliability are closely connected.

[Portfolio and contact](https://ppsudipta.github.io/#contact) · [LinkedIn](https://www.linkedin.com/in/ppsudipta/)

[Full engineering catalog and implementation reviews](https://github.com/ppsudipta/ppsudipta.github.io/pull/20)
