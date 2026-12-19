# Sudipta Patra

**DevOps Engineer · Platform Engineering · Cloud Infrastructure · Reliability & AIOps**

I bring 9+ years in IT across backend engineering, AWS infrastructure and CI/CD. My focus is making application delivery repeatable, infrastructure reviewable and incidents easier to diagnose — from Linux and the network to the service and database.

[Engineering portfolio](https://ppsudipta.github.io/) · [Interactive labs](https://ppsudipta.github.io/#projects) · [LinkedIn](https://www.linkedin.com/in/ppsudipta/) · [Contact](https://ppsudipta.github.io/#contact)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ppsudipta/ppsudipta/main/assets/engineering-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ppsudipta/ppsudipta/main/assets/engineering-light.png">
  <img src="https://raw.githubusercontent.com/ppsudipta/ppsudipta/main/assets/engineering-dark.png" alt="Engineering lifecycle: provision with AWS and Terraform, deliver with Docker and CI/CD, observe metrics and logs, recover with SRE and advisory AIOps.">
</picture>

## Start here

| Engineering case | What you can inspect |
| --- | --- |
| [Release reliability gate](https://github.com/ppsudipta/ppsudipta.github.io/tree/main/projects/06-release-reliability-lab) | Python and real loopback HTTP requests: evaluate a healthy release, reject a synthetic regression, verify recovery. [CI runs](https://github.com/ppsudipta/ppsudipta.github.io/actions/workflows/release-reliability-tests.yml) |
| [AIOps incident triage](https://github.com/ppsudipta/ppsudipta.github.io/tree/main/projects/05-aiops-incident-triage) | Offline log classification, ranked evidence, input bounds and human-reviewed checks. Optional AWS Lambda/Bedrock configuration; no cloud deployment or paid inference claimed. [Try the browser demo](https://ppsudipta.github.io/#aiops-lab) |
| [Local DevSecOps platform — implementation and review](https://github.com/ppsudipta/ppsudipta.github.io/pull/19) | Python service, versioned ML artifact, evaluation gate, container and Kubernetes configurations, GitOps and Prometheus/Grafana. Review includes CI security findings; it is not a production deployment. |

**One experiment, three decisions.** The release gate deliberately injects failures into an otherwise-ready candidate:

| Baseline | Candidate | Recovery |
| :---: | :---: | :---: |
| 20/20 requests succeed | 17/20 requests succeed | 20/20 requests succeed |
| Evaluate | Reject | Verify |

These are reproducible synthetic lab results, not production availability or performance metrics. The code, assumptions and limitations are documented.

## Infrastructure and operational foundations

| Repository | Engineering focus |
| --- | --- |
| [aws-vpc-terraform-demo](https://github.com/ppsudipta/aws-vpc-terraform-demo) | VPC, subnet segmentation, routing and Terraform validation |
| [k8s-workload-resilience-demo](https://github.com/ppsudipta/k8s-workload-resilience-demo) | Deployment rollouts, probes, resource requests and autoscaling |
| [ansible-linux-baseline](https://github.com/ppsudipta/ansible-linux-baseline) | Idempotent Linux configuration and Bash health checks |
| [docker-laravel-mysql-cicd](https://github.com/ppsudipta/docker-laravel-mysql-cicd) | Multi-service runtime, health-aware startup and CI validation |
| [mysql-backup-triage-toolkit](https://github.com/ppsudipta/mysql-backup-triage-toolkit) | Retention-managed backups and database incident diagnosis |

These repositories are independent technical labs. They complement, rather than substitute for, professional production experience.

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
