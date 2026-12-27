# Sudipta Patra

**Senior DevOps Engineer · Platform Engineering · Cloud Infrastructure · Reliability & AIOps**

I bring 9+ years in IT, including six years at i-Serve Malaysia where I combined backend engineering with AWS infrastructure, Linux, Docker, Kubernetes and Git-based release delivery, followed by DevOps ownership at Tixstock. My focus is making application delivery repeatable, infrastructure reviewable and incidents easier to diagnose — from Linux and the network to the service and database.

[Download CV (PDF)](https://ppsudipta.github.io/assets/Sudipta_Patra_DevOps_Engineer_CV.pdf) · [Engineering portfolio](https://ppsudipta.github.io/) · [Interactive labs](https://ppsudipta.github.io/#projects) · [LinkedIn](https://www.linkedin.com/in/ppsudipta/) · [Credly](https://www.credly.com/users/ppsudipta) · [Contact](https://ppsudipta.github.io/#contact) · [ppsudipta@gmail.com](mailto:ppsudipta@gmail.com)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ppsudipta/ppsudipta/main/assets/engineering-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ppsudipta/ppsudipta/main/assets/engineering-light.png">
  <img src="https://raw.githubusercontent.com/ppsudipta/ppsudipta/main/assets/engineering-dark.png" alt="Engineering lifecycle: provision with AWS and Terraform, deliver with Docker and CI/CD, observe metrics and logs, recover with SRE and advisory AIOps.">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ppsudipta/ppsudipta/main/assets/engineering-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ppsudipta/ppsudipta/main/assets/engineering-light.png">
  <img src="https://raw.githubusercontent.com/ppsudipta/ppsudipta/main/assets/engineering-dark.png" alt="Engineering lifecycle: provision with AWS and Terraform, deliver with Docker and CI/CD, observe metrics and logs, recover with SRE and advisory AIOps.">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://githubusercontent.com">
  <source media="(prefers-color-scheme: light)" srcset="https://githubusercontent.com">
  <img src="https://githubusercontent.com" alt="GitHub contribution grid snake animation">
</picture>



## Start here

| Engineering case | What you can inspect |
| --- | --- |
| [HTTP Release Gate](https://github.com/ppsudipta/HTTP-Release-Gate) | Block a build on response errors, missing JSON keys or excessive p95 latency. [Install from PyPI](https://pypi.org/project/http-release-gate/) · [Calculate a policy](https://ppsudipta.github.io/notes/release-gates.html#release-budget) · [CI evidence](https://github.com/ppsudipta/HTTP-Release-Gate/actions/runs/52066623622) |
| [SentinelOps — AIOps incident intelligence](https://github.com/ppsudipta/sentinelops) | Multivariate anomaly detection, dependency-aware incident ranking and human-approved Kubernetes remediation; synthetic evaluation and local reference implementation. [Portfolio](https://ppsudipta.github.io/#projects) · [![CI](https://github.com/ppsudipta/sentinelops/actions/workflows/sentinelops.yml/badge.svg?branch=main)](https://github.com/ppsudipta/sentinelops/actions/workflows/sentinelops.yml) |
| [Amazon EKS delivery platform](https://github.com/ppsudipta/aws-eks-platform) | Private endpoint policy, independent blue and green deployments, and reversible traffic switching. [Mocked AWS and local Kubernetes checks](https://github.com/ppsudipta/aws-eks-platform/actions/workflows/verify.yml) · [![CI](https://github.com/ppsudipta/aws-eks-platform/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/ppsudipta/aws-eks-platform/actions/workflows/verify.yml) |
| [Platform engineering](https://github.com/ppsudipta/platform-engineering) | Two ready replicas on kind. A separate Compose test injected 33 HTTP failures in 100 requests, followed by 80 successful requests. [Dashboard](https://github.com/ppsudipta/platform-engineering/releases/download/v0.1.0/grafana.png) · [Rollout](https://github.com/ppsudipta/platform-engineering/releases/download/v0.1.0/kubernetes.png) · [Runtime evidence](https://ppsudipta.github.io/#runtime-evidence) · [![CI](https://github.com/ppsudipta/platform-engineering/actions/workflows/platform-lab.yml/badge.svg?branch=main)](https://github.com/ppsudipta/platform-engineering/actions/workflows/platform-lab.yml) |
| [AIOps incident triage](https://github.com/ppsudipta/aiops-incident-triage) | Offline log classification, ranked evidence, input bounds and human-reviewed checks. Optional AWS Lambda/Bedrock configuration; no cloud deployment or paid inference claimed. [Try the browser demo](https://ppsudipta.github.io/#aiops-lab) · [![CI](https://github.com/ppsudipta/aiops-incident-triage/actions/workflows/aiops-lab-tests.yml/badge.svg?branch=main)](https://github.com/ppsudipta/aiops-incident-triage/actions/workflows/aiops-lab-tests.yml) |

**Why check latency if the API returned 200?** In a controlled CI run, all 20 responses contained valid JSON. Two delayed responses pushed p95 over the 250 ms budget. HTTP Release Gate blocked that candidate. [Compare the measured results](https://github.com/ppsudipta/HTTP-Release-Gate/releases/download/v0.4.0/latency.gif) or [add the GitHub Action](https://github.com/ppsudipta/HTTP-Release-Gate#github-actions).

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
Expanded from backend engineering into AWS infrastructure and DevOps ownership for ZAPP Wallet, Pay4U and UPayMe: production Linux operations, Docker and Kubernetes delivery, Git/GitLab release automation, cross-layer production troubleshooting, MySQL performance and mentoring a 5–6 engineer backend team.

Earlier backend engineering work includes API integrations, application delivery and relational data design. See the [career timeline](https://ppsudipta.github.io/#experience) for the full history.

## Certifications & verified digital credentials

[View on Credly](https://www.credly.com/users/ppsudipta) · [Portfolio credentials](https://ppsudipta.github.io/credentials.html)

Public, accepted badges are synchronized daily. Training and skill badges are identified separately from professional certifications.

<!-- CREDLY:START -->
<table>
<thead><tr><th>Badge</th><th>Credential</th><th>Issuer</th><th>Issued</th></tr></thead>
<tbody>
<tr><td><a href="https://www.credly.com/badges/3e2bf0f1-8101-4d73-a32d-ffc5f3c1aaf6/public_url"><img src="https://images.credly.com/images/2cbe3a92-3a2b-45df-aeab-be58097fdf5f/blob" width="64" height="64" alt="Create Your First Gemini Application"></a></td><td><a href="https://www.credly.com/badges/3e2bf0f1-8101-4d73-a32d-ffc5f3c1aaf6/public_url">Create Your First Gemini Application</a><br><sub>Skill / validation badge</sub></td><td>Google Cloud</td><td>2026-12-21</td></tr>
<tr><td><a href="https://www.credly.com/badges/28578973-0fbb-4b0a-8abc-7fe6a0ddb91c/public_url"><img src="https://images.credly.com/images/247efe36-9fa6-4209-ad56-0fd522283872/blob" width="64" height="64" alt="AWS Educate Machine Learning Foundations - Training Badge"></a></td><td><a href="https://www.credly.com/badges/28578973-0fbb-4b0a-8abc-7fe6a0ddb91c/public_url">AWS Educate Machine Learning Foundations - Training Badge</a><br><sub>Training / learning badge</sub></td><td>Amazon Web Services Training and Certification</td><td>2026-11-07</td></tr>
<tr><td><a href="https://www.credly.com/badges/ad8a1074-f00b-436e-9c48-845b5af4e26e/public_url"><img src="https://images.credly.com/images/e50c657a-edd9-4c93-b1cf-2b6634b54abf/blob" width="64" height="64" alt="AWS Educate Introduction to Generative AI - Training Badge"></a></td><td><a href="https://www.credly.com/badges/ad8a1074-f00b-436e-9c48-845b5af4e26e/public_url">AWS Educate Introduction to Generative AI - Training Badge</a><br><sub>Training / learning badge</sub></td><td>Amazon Web Services Training and Certification</td><td>2026-11-07</td></tr>
<tr><td><a href="https://www.credly.com/badges/954e1884-304a-4920-86a9-becf27f0bd5d/public_url"><img src="https://images.credly.com/images/e51a8579-188d-4363-8ed1-12ad164ef57b/blob" width="64" height="64" alt="AWS Educate Introduction to Cloud 101 - Training Badge"></a></td><td><a href="https://www.credly.com/badges/954e1884-304a-4920-86a9-becf27f0bd5d/public_url">AWS Educate Introduction to Cloud 101 - Training Badge</a><br><sub>Training / learning badge</sub></td><td>Amazon Web Services Training and Certification</td><td>2026-10-31</td></tr>
</tbody>
</table>
<!-- CREDLY:END -->

## Engineering articles

- [Release gates and safe rollback](https://ppsudipta.github.io/notes/release-gates.html)
- [Observability before rollback](https://ppsudipta.github.io/notes/observe-before-rollback.html)
- [ML release contracts](https://ppsudipta.github.io/notes/ml-release-contract.html)

## Technical toolchain

| Domain | Technologies and practices |
| --- | --- |
| Cloud & infrastructure | AWS, Linux, networking, Terraform, Ansible, Bash |
| Delivery | Docker, Git, GitLab CI/CD, GitHub Actions |
| Professional container delivery | Docker, Kubernetes, Git/GitLab, release automation |
| Platform & reliability labs | EKS architecture, Kubernetes rollout and recovery checks, SRE, Prometheus/Grafana configuration, GitOps |
| AI infrastructure labs | Python, AIOps log triage, model versioning and evaluation, LLMOps advisory contracts, optional Bedrock/Lambda design |
| Application engineering | PHP, Laravel, REST APIs, MySQL, database performance |

## Additional work

- [EMI processing system](https://github.com/ppsudipta/emi) — Laravel technical assignment demonstrating repository/service separation and payment schedule calculation.
- [Role-based content approval](https://github.com/ppsudipta/role-based-content-approval) — REST APIs, policy-based authorization and activity logging.
- [DevOps practice journal](https://github.com/ppsudipta/Nov2026_164_Pathnex) — ongoing hands-on exercises in Terraform, Kubernetes, Ansible, shell scripting and CI/CD.

## Let's discuss engineering work

Open to Senior DevOps, Platform Engineering and Site Reliability Engineering opportunities. I am particularly interested in teams where application delivery, infrastructure automation and reliability are closely connected.

[Portfolio and contact](https://ppsudipta.github.io/#contact) · [LinkedIn](https://www.linkedin.com/in/ppsudipta/)
