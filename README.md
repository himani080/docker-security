# docker-security — sample repo for image scanning

This repository contains a tiny Flask app, a `Dockerfile`, a `Jenkinsfile`, and a `deployment.yaml` so you can build and scan a container image and document High/Critical CVEs.

Steps to reproduce locally
1. Build the image:

```powershell
docker build -t docker-security:latest .
```

2. Scan the image with Docker Scan (Snyk) or Trivy:

```powershell
docker scan docker-security:latest
# or if you prefer Trivy (install it first):
trivy image docker-security:latest
```

3. Note any High or Critical CVEs found. Recommended fixes are typically:
- update base image (e.g., use a newer `python:3.11-slim`)
- pin & upgrade dependencies to safe versions in `requirements.txt`
- remove unnecessary packages and use multi-stage builds where possible

What to include in the final report
- Screenshots of scan results showing any High/Critical findings
- A short remediation section listing fixes applied (base image bump, package upgrades)
- Updated `Dockerfile` or `requirements.txt` if changes were needed

Placeholders
- This README includes placeholders for screenshots and the CVE list; replace them after running scans.
