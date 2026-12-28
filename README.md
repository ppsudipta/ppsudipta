## Hey, I’m Sudipta 👋

I used to write payment APIs in PHP. These days I build the pipelines that decide whether an API gets to ship. I still like a good MySQL mystery.

I work with AWS, Terraform and Kubernetes. Here on GitHub, I’m building [HTTP Release Gate](https://github.com/ppsudipta/HTTP-Release-Gate) and experimenting with [incident investigation in SentinelOps](https://github.com/ppsudipta/sentinelops).

### Would you ship it? 🚦

Your checkout API just passed its health check. Then your CI runner asks for an order.

```http
HTTP/1.1 200 OK
Content-Type: text/html

<title>Sign in</title>
```

<details>
<summary><strong>Ship it or block it? Reveal the verdict</strong></summary>

**Block it.** We asked for an order and got a login page. The server answered, but the checkout client is still waiting for JSON.

Try both cases locally with Python 3.10+ and pipx. Each demo starts its own service.

```sh
pipx install http-release-gate
http-release-gate --demo healthy --format text
http-release-gate --demo login --format text
```

The second command exits with code `1` on purpose. [See the GitHub Actions example](https://github.com/ppsudipta/HTTP-Release-Gate/blob/main/examples/github-actions.yml).

</details>

**What’s the strangest thing you’ve seen return a 200?** [Share a minimal example](https://github.com/ppsudipta/HTTP-Release-Gate/issues/new) with fake data. It might become the next test case.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ppsudipta/ppsudipta/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ppsudipta/ppsudipta/output/github-snake.svg" />
  <img width="100%" alt="Contribution graph, drawn as a snake" src="https://raw.githubusercontent.com/ppsudipta/ppsudipta/output/github-snake.svg" />
</picture>

<sub>My only deployment that eats its own history. 🐍</sub>

[Open issues](https://github.com/ppsudipta/HTTP-Release-Gate/issues) · [Portfolio](https://ppsudipta.github.io/) · [LinkedIn](https://www.linkedin.com/in/ppsudipta/) · [Email](mailto:sudipta.patra2@gmail.com)
