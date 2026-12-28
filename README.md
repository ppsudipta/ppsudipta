# Sudipta Patra

**DevOps Engineer**

Linux, AWS, Terraform, Ansible, Docker, GitLab CI/CD  
PHP, Laravel, MySQL

[sudipta.patra2@gmail.com](mailto:sudipta.patra2@gmail.com) · +91 96810 20205 · [LinkedIn](https://www.linkedin.com/in/ppsudipta/) · [Portfolio](https://ppsudipta.github.io/) · [CV](https://ppsudipta.github.io/assets/Sudipta_Patra_DevOps_Engineer_CV.pdf)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/path-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/path-light.svg" />
  <img src="./assets/path-light.svg" alt="Two halves of the same work: PHP, Laravel, and MySQL; and Linux, AWS, Terraform, Ansible, Docker, and GitLab CI/CD." />
</picture>

## The work

I spent years inside the application before the infrastructure had my name on it. The products were PHP. The framework became Laravel. The data was MySQL: schemas, payment flows, and queries that had to stay fast when the wallet or the loan book was busy. That is still the way I read a production fault. A slow host, a bad release, and a tired query arrive as one incident.

At i-Serve Malaysia, from June 2019 to May 2025, that application work was the job and then it grew. I architected high-volume REST APIs for fintech products and digital wallets, including the payment flows and the MySQL underneath them. I mentored a backend group of five or six through code review and shared API standards. In the same years I took ownership of the AWS infrastructure and moved delivery off manual deployment onto a repeatable pipeline. The people who had written the API were now also responsible for the machine it ran on.

WL Digital is the present tense. The company is part of Tixstock. Since January 2026 I have owned the cloud and the CI/CD path for Tixstock and TX Trade, both Laravel platforms for the live-event business. Terraform provisions the VPC, EC2, RDS, and IAM. Ansible and Bash keep the production Linux hosts consistent. Docker packages the service. GitLab CI/CD runs the tests and the deployment. When something breaks I follow it across the host, the pipeline, and the application, and the MySQL background is what shortens that trace.

Before i-Serve I was already shipping that kind of software. At Techexactly I led junior developers and QA from estimation through the weekly Agile release, and I used EC2 and S3 where a client platform had to hold. At Crystal Planet I delivered PHP applications, third-party API integrations, and custom data models, including marketplace features in a team of five to seven.

## PHP, Laravel, MySQL

This is the application half of the work. The platforms below sit on it. The current products are still Laravel, still REST, still MySQL. The older ones are where the payment APIs and the schema discipline came from.

### Tixstock

WL Digital · Laravel, REST APIs, MySQL · January 2026 – Present  
[tixstock.com](https://tixstock.com/)

B2B live-events platform. Ticket suppliers connect to marketplaces, travel platforms, loyalty programmes, and super-apps. The product is Laravel and MySQL. I own the delivery around it: Terraform on AWS, Ansible and Bash on Linux, Docker images, and GitLab CI/CD for test and release.

### TX Trade

WL Digital · Laravel, REST APIs, MySQL · January 2026 – Present  
[tx-trade.com](https://tx-trade.com/)

B2B product for travel, hospitality, and concierge partners. They search a live event catalogue and manage quotes. Same Laravel and MySQL application model as Tixstock, and the same release path: Docker images, GitLab CI/CD, Terraform-managed AWS, including RDS.

### ZAPP Wallet

i-Serve Malaysia · Laravel, REST APIs, MySQL · June 2022 – March 2025

E-wallet APIs: transactions, vouchers, promotions, deals, and rewards. I owned the MySQL design and the query performance. The backend group was five or six people, inside a cross-functional team of thirty to thirty-five.

### Pay4U

i-Serve Malaysia · Laravel, payment APIs, MySQL · June 2019 – September 2023

Payment APIs for six loan categories, plus alternative payment methods. I designed those APIs in a backend team of two or three. The data model and the payment workflow were the product.

### UPayMe

i-Serve Malaysia · Laravel, payment APIs, MySQL, AWS · November 2020 – October 2021

Mobile payment application. I led the payment API work: several online payment modes, and the workflows that moved money through them, in a team of four or five. AWS was already part of this one.

### Earlier PHP delivery

Techexactly, December 2017 – May 2019. Senior PHP work, a team of junior developers and QA, weekly releases, and AWS (EC2, S3) under the client platforms.

Crystal Planet Solutions, May 2016 – November 2017. PHP web applications, third-party API integrations, custom data models, and marketplace transactions.

The application tools I still use are PHP, Laravel, REST, webhooks, JWT, API security, MySQL, and payment gateways. Git is how the change is reviewed: branches, merge requests, and code review. I have also managed and mentored engineers, and I have carried production support for the systems above.

## The platform

This is what I operate now for Tixstock and TX Trade, and what I had already taken on at i-Serve when releases stopped being manual.

Production Linux is administered directly. Bash, services, logs, permissions, and configuration stay consistent because Ansible is the way a change lands on more than one host. When a box is wrong, the troubleshooting starts there.

AWS is the estate. VPC, EC2, RDS, IAM, S3, Elastic Load Balancing, ECR, and CloudWatch. Terraform is how those accounts are provisioned, so the network, the instances, the database, and the roles can be read and reviewed.

Delivery is Docker and GitLab CI/CD. The image is the unit. The pipeline tests it and deploys it. Kubernetes is part of the container practice alongside Docker. GitLab is where the release is automated.

The point of keeping the application and the platform in one pair of hands is diagnosis. A failed deploy, a host that cannot serve, and a MySQL query that folded under load are investigated as one system.

## Roles

**DevOps Engineer, WL Digital (Tixstock)**  
January 2026 – Present. Cloud infrastructure and CI/CD for Tixstock and TX Trade.

**Senior PHP Developer, i-Serve Malaysia**  
June 2019 – May 2025. Fintech and wallet APIs, MySQL, AWS, and the move to repeatable releases. Backend group of 5–6.

**Senior PHP Developer, Techexactly (Navkiran Infotech)**  
December 2017 – May 2019. Delivery lead for junior developers and QA, weekly Agile releases, AWS EC2 and S3.

**Software Developer, Crystal Planet Solutions**  
May 2016 – November 2017. PHP applications, integrations, and marketplace features.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ppsudipta/ppsudipta/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ppsudipta/ppsudipta/output/github-snake.svg" />
  <img alt="Contribution graph, drawn as a snake" src="https://raw.githubusercontent.com/ppsudipta/ppsudipta/output/github-snake.svg" />
</picture>
