## Hey, I’m Sudipta 👋

**DevOps engineer · AWS · Kubernetes · AIOps**

I’m the **creator and maintainer of [HTTP Release Gate](https://github.com/ppsudipta/HTTP-Release-Gate)**, an open-source CI/CD tool that catches broken API responses and slow requests before deployment.

My backend specialty is **PHP, Laravel and MySQL**. I’ve built payment APIs, designed database schemas and tuned slow queries.

[**Discuss a DevOps project**](mailto:sudipta.patra2@gmail.com?subject=DevOps%20project%20enquiry) · [LinkedIn](https://www.linkedin.com/in/ppsudipta/) · [Portfolio](https://ppsudipta.github.io/)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/release-recovery-dark.svg">
  <img width="100%" src="./assets/release-recovery-light.svg" alt="Release and recovery simulation. A Git push triggers CI, Docker image publication and a Kubernetes rollout. Prometheus flags a failed pod. SentinelOps proposes a restart, an operator approves it, and all three pods become ready.">
</picture>

### 🚦 You’re on call. Would you ship it?

Two builds of a sample API. All 40 requests returned `200 OK`. Your team’s p95 latency limit is **250 ms**.

| CI check | Build A | Build B |
| :--- | ---: | ---: |
| Successful responses | 20/20 | 20/20 |
| p95 latency | 0.54 ms | 400.64 ms |

Pick a move to see what happens.

<details>
<summary><strong>🟢 Ship both builds</strong></summary>

Every request succeeded, but Build B missed the speed target by **150.64 ms**. A status check alone would let it through.

Which build met both conditions?

</details>

<details>
<summary><strong>🟡 Ship A and hold B</strong></summary>

**That’s the call.** A passed both checks. B crossed the latency limit, so the pipeline should stop it before deployment.

These numbers come from a [real CI demo](https://github.com/ppsudipta/HTTP-Release-Gate/blob/main/docs/latency.png). [Watch the check run](https://github.com/ppsudipta/HTTP-Release-Gate/releases/download/v0.7.0/latency.gif) or [try it in GitHub Actions](https://github.com/ppsudipta/HTTP-Release-Gate/blob/main/examples/github-actions.yml).

</details>

<details>
<summary><strong>🔴 Restart the Kubernetes pods</strong></summary>

We only have CI results. There’s no evidence that a running pod is unhealthy. I’d hold B, repeat the test under the same load and compare traces before touching the cluster.

That’s a design choice in [SentinelOps](https://github.com/ppsudipta/sentinelops) too. The model ranks possible causes. A human approves any restart.

</details>

### What I’m building

- **[HTTP Release Gate](https://github.com/ppsudipta/HTTP-Release-Gate)** checks latency, error rates and JSON responses. It can catch a login page masquerading as a JSON response with `200 OK`.
- **[SentinelOps](https://github.com/ppsudipta/sentinelops)** uses Isolation Forest to flag unusual Prometheus metrics, then follows service dependencies to suggest where to investigate first.
- **[EKS delivery platform](https://github.com/ppsudipta/aws-eks-platform)** lets you preview a release, switch traffic and roll back. The automated tests exercise the switch on a local Kubernetes cluster.

<details>
<summary><strong>🧰 Explore my stack</strong> · Infrastructure, delivery, observability, AI and backend</summary>

| Area | Tools I use or explore in labs |
| --- | --- |
| [AWS infrastructure](https://github.com/ppsudipta/terraform-aws-multi-az-vpc) | Terraform, VPC, EC2, IAM, S3, RDS, ELB, ECR, EKS, Lambda |
| [Systems and automation](https://github.com/ppsudipta/ansible-linux-baseline) | Linux, Bash, Ansible, Python, Git |
| [Containers and GitOps](https://github.com/ppsudipta/kubernetes-workload-resilience) | Docker, Compose, Kubernetes, Helm, Kustomize, Argo CD, kind, Nginx |
| [CI/CD and security](https://github.com/ppsudipta/HTTP-Release-Gate/blob/main/examples/README.md) | GitLab CI/CD, GitHub Actions, Jenkins, Trivy, pytest |
| [Observability](https://github.com/ppsudipta/platform-engineering) | Prometheus, Grafana, CloudWatch, alerting and fault injection |
| [AI and incident triage](https://github.com/ppsudipta/aiops-incident-triage) | Python, Isolation Forest, log classification, optional Amazon Bedrock summaries |
| [Application development](https://github.com/ppsudipta/docker-laravel-mysql-cicd) | PHP, Laravel, MySQL, REST APIs, webhooks, JWT |
| Other tools I’m exploring | Google Cloud, Ollama, Qwen, Playwright |

</details>

### Let’s work together

**Have a flaky pipeline, an AWS networking problem or a Kubernetes rollout that keeps failing?** [Email me](mailto:sudipta.patra2@gmail.com?subject=DevOps%20project%20enquiry) with your stack, the problem and your target outcome.

**Want to contribute?** [Pick an open issue](https://github.com/ppsudipta/HTTP-Release-Gate/issues) or [share a surprising HTTP 200](https://github.com/ppsudipta/HTTP-Release-Gate/issues/new?title=Test%20case%3A%20Unexpected%20HTTP%20200). A tiny example with fake data could become our next regression test.
