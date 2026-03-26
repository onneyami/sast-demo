# SAST Integration Demo: SonarQube + Trivy in CI/CD

This project demonstrates Static Application Security Testing (SAST) integration into CI/CD pipelines using SonarQube for application code and Trivy for Infrastructure as Code (IaC).

## Purpose

- Understand SAST importance in DevSecOps.
- Integrate SonarQube for Python application analysis.
- Use Trivy to scan Dockerfiles, Kubernetes manifests, and Terraform.
- Configure GitHub Actions to fail on critical issues.

## Technologies

- SonarQube
- Trivy
- GitHub Actions
- Python (Flask)
- Terraform
- Kubernetes (manifests)

## Setup

### 1. Local SonarQube (optional)

```bash
./scripts/start-sonarqube.sh
```

Access at `http://localhost:9000` (admin/admin).

### 2. Run scans manually

```
# SonarQube
sonar-scanner -Dsonar.projectKey=sast-demo \
  -Dsonar.sources=app \
  -Dsonar.host.url=http://localhost:9000 \
  -Dsonar.login=your-token

# Trivy (filesystem)
trivy fs --severity HIGH,CRITICAL .

# Trivy (IaC)
trivy config iac/
```

## CI/CD Integration

The GitHub Actions workflow runs on every push to `main` and pull requests:

1. **SonarQube** – scans Python code for bugs, vulnerabilities, and code smells.
2. **Trivy (filesystem)** – scans entire repository for vulnerabilities (Dockerfiles, configs).
3. **Trivy (repository)** – scans for IaC misconfigurations (Terraform, K8s).
   * Fails if any CRITICAL or HIGH severity issues found.

Results are uploaded to GitHub Security tab (SARIF format).
