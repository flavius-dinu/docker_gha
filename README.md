# Docker image in a GitHub Actions Workflow

This project is part of the 7 DevOps Projects I recommend you build to get hired in 2027.

[![The 7 DevOps Projects I'd Build to Get Hired in 2027](https://img.youtube.com/vi/Fwr730pM6Pc/maxresdefault.jpg)](https://www.youtube.com/watch?v=Fwr730pM6Pc)

A small Python API with a `/health` endpoint and a test for it, containerized and shipped with a GitHub
Actions workflow that tests every pull request and pushes an image to GitHub Container Registry on every
merge to `main`. The production Dockerfile and the workflow were written with Claude Code, then reviewed
with the checklists below.

## What's in here

| File | What it is |
|---|---|
| `Dockerfile.naive` | The 5-line Dockerfile most tutorials show you |
| `Dockerfile` | The production one: multi-stage, slim base pinned by tag and digest, non-root user |
| `.dockerignore` | Keeps `.git`, `.env`, tests and local artifacts out of the image |
| `.github/workflows/ci.yml` | Tests on pull requests, builds and pushes to GHCR only on `main` |

## Run it locally

```bash
docker build -f Dockerfile.naive -t api:naive .
docker build -t api:multistage .
docker run -d -p 8000:8000 api:multistage
curl localhost:8000/health
```

| Image | Size | Trivy critical |
|---|---|---|
| `api:naive` | 1.25 GB | 5 |
| `api:multistage` | ~200 MB | 0 |

Most of the size drop comes from the slim base image. Multi-stage lets you keep a slim runtime while still
having a full toolchain when a dependency needs compiling.

## Dockerfile review checklist

1. Is the base image pinned to a specific version, not `latest`?
2. Are dependencies copied and installed before the source code, so a code change doesn't reinstall everything?
3. Does it run as a non-root user?
4. Is there a `.dockerignore` with `.git` and `.env` in it?
5. Does the final stage contain only what the app needs to run?

## Workflow review checklist

1. **Permissions** are set explicitly: `contents: read`, plus `packages: write` only on the job that pushes.
2. **No push on pull requests**: log in and push run only on a push to `main`.
3. **Actions are pinned** to a full commit SHA, not a tag. Tags can be moved, SHAs can't.
4. **Image tags** include the commit SHA (via `docker/metadata-action`), not only `latest`.
5. **The build needs the tests**: `needs: test`.

No secret is needed for GHCR: the workflow uses the built-in `GITHUB_TOKEN`, which is short-lived and
expires when the job ends.

## Pull the image

```bash
docker pull ghcr.io/flavius-dinu/docker_gha:latest
```

## Next step

Scan the image with Trivy in the pipeline and fail the build on critical findings.

New to GitHub Actions? Start with [GitHub Actions Explained](https://youtu.be/xO5P-tu4a_4).
