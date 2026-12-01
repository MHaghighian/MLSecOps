# Developer Certificate of Origin (DCO)

This project requires the [Developer Certificate of Origin](https://developercertificate.org/) for every commit.

By signing off, you assert that you have the right to submit the contribution under the project license ([CC BY-SA 4.0](LICENSE)).

## How to sign off

Add a `Signed-off-by` line to every commit (use the same name and email as your Git identity):

```bash
git commit -s -m "docs: fix typo in chapter 6"
```

Or append manually:

```text
Signed-off-by: Your Name <you@example.com>
```

Third-party contributor pull requests without DCO sign-off on all commits will fail the `dco` check (repository maintainers editing directly or via the GitHub Web UI and automated dependency bots are exempt).

See also [CONTRIBUTING.md](CONTRIBUTING.md).
