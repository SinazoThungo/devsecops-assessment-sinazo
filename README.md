## DevSecOps Principles

### 1. Test Cases for Block 1: Security Automation:

1. Secret Scanning

- The engine could scan, identify and classify the secrets accordingly

2. Scanning multiple files (Added different files with secrets under `/tests`)

- The engine could detect all the 12 secrets exposed in the different file


3. Added a *False Positive* using an excluded sequence of characters `placeholder` assigned to a variable named `password`

- The engine was able to deduce that this is an allowed value for the `password` variable



----
###### OUTPUTS
---

```sh
Secrets scan: FAIL
Total findings: 12
Report: assess/reports/secrets.json

```

```json
{
  "scanner": "gitleaks",
  "scan_type": "secrets",
  "status": "FAIL",
  "total": 12,
  "findings": [
    {
      "fingerprint": "91d47ed01d260aff09eb210d96eb7973fd1e715c:scripts/security-automation/tests/secrets.json:hardcoded-password:3",
      "rule": "hardcoded-password",
      "description": "Hardcoded password detected",
      "file": "scripts/security-automation/tests/secrets.json",
      "line": 3,
      "commit": "91d47ed01d260aff09eb210d96eb7973fd1e715c",
      "entropy": 4.011365,
      "confidence": 80,
      "remediation": "Reset the password and use a secrets manager."
    },
    {
      "fingerprint": "91d47ed01d260aff09eb210d96eb7973fd1e715c:scripts/security-automation/tests/secrets.json:generic-api-key:2",
      "rule": "generic-api-key",
      "description": "Detected a Generic API Key, potentially exposing access to various services and sensitive operations.",
      "file": "scripts/security-automation/tests/secrets.json",
      "line": 2,
      "commit": "91d47ed01d260aff09eb210d96eb7973fd1e715c",
      "entropy": 3.75,
      "confidence": 60,
      "remediation": "Revoke the token and issue a secure replacement."
    },
    {
      "fingerprint": "91d47ed01d260aff09eb210d96eb7973fd1e715c:scripts/security-automation/tests/secrets.java:generic-api-key:2",
      "rule": "generic-api-key",
      "description": "Detected a Generic API Key, potentially exposing access to various services and sensitive operations.",
      "file": "scripts/security-automation/tests/secrets.java",
      "line": 2,
      "commit": "91d47ed01d260aff09eb210d96eb7973fd1e715c",
      "entropy": 3.7219281,
      "confidence": 60,
      "remediation": "Revoke the token and issue a secure replacement."
    },
    {
      "fingerprint": "91d47ed01d260aff09eb210d96eb7973fd1e715c:scripts/security-automation/tests/secrets.java:generic-api-key:4",
      "rule": "generic-api-key",
      "description": "Detected a Generic API Key, potentially exposing access to various services and sensitive operations.",
      "file": "scripts/security-automation/tests/secrets.java",
      "line": 4,
      "commit": "91d47ed01d260aff09eb210d96eb7973fd1e715c",
      "entropy": 3.7219281,
      "confidence": 60,
      "remediation": "Revoke the token and issue a secure replacement."
    },
    {
      "fingerprint": "91d47ed01d260aff09eb210d96eb7973fd1e715c:scripts/security-automation/tests/secrets.java:hardcoded-password:3",
      "rule": "hardcoded-password",
      "description": "Hardcoded password detected",
      "file": "scripts/security-automation/tests/secrets.java",
      "line": 3,
      "commit": "91d47ed01d260aff09eb210d96eb7973fd1e715c",
      "entropy": 3.787144,
      "confidence": 80,
      "remediation": "Reset the password and use a secrets manager."
    },
    {
      "fingerprint": "91d47ed01d260aff09eb210d96eb7973fd1e715c:scripts/security-automation/tests/secrets.json:generic-api-key:4",
      "rule": "generic-api-key",
      "description": "Detected a Generic API Key, potentially exposing access to various services and sensitive operations.",
      "file": "scripts/security-automation/tests/secrets.json",
      "line": 4,
      "commit": "91d47ed01d260aff09eb210d96eb7973fd1e715c",
      "entropy": 3.75,
      "confidence": 60,
      "remediation": "Revoke the token and issue a secure replacement."
    },
    {
      "fingerprint": "91d47ed01d260aff09eb210d96eb7973fd1e715c:scripts/security-automation/tests/secrets.html:generic-api-key:4",
      "rule": "generic-api-key",
      "description": "Detected a Generic API Key, potentially exposing access to various services and sensitive operations.",
      "file": "scripts/security-automation/tests/secrets.html",
      "line": 4,
      "commit": "91d47ed01d260aff09eb210d96eb7973fd1e715c",
      "entropy": 3.75,
      "confidence": 60,
      "remediation": "Revoke the token and issue a secure replacement."
    },
    {
      "fingerprint": "91d47ed01d260aff09eb210d96eb7973fd1e715c:scripts/security-automation/tests/secrets.html:generic-api-key:6",
      "rule": "generic-api-key",
      "description": "Detected a Generic API Key, potentially exposing access to various services and sensitive operations.",
      "file": "scripts/security-automation/tests/secrets.html",
      "line": 6,
      "commit": "91d47ed01d260aff09eb210d96eb7973fd1e715c",
      "entropy": 3.625,
      "confidence": 60,
      "remediation": "Revoke the token and issue a secure replacement."
    },
    {
      "fingerprint": "91d47ed01d260aff09eb210d96eb7973fd1e715c:scripts/security-automation/tests/secrets.html:hardcoded-password:5",
      "rule": "hardcoded-password",
      "description": "Hardcoded password detected",
      "file": "scripts/security-automation/tests/secrets.html",
      "line": 5,
      "commit": "91d47ed01d260aff09eb210d96eb7973fd1e715c",
      "entropy": 3.625,
      "confidence": 80,
      "remediation": "Reset the password and use a secrets manager."
    },
    {
      "fingerprint": "91d47ed01d260aff09eb210d96eb7973fd1e715c:scripts/security-automation/tests/secrets.yml:generic-api-key:1",
      "rule": "generic-api-key",
      "description": "Detected a Generic API Key, potentially exposing access to various services and sensitive operations.",
      "file": "scripts/security-automation/tests/secrets.yml",
      "line": 1,
      "commit": "91d47ed01d260aff09eb210d96eb7973fd1e715c",
      "entropy": 3.7219281,
      "confidence": 60,
      "remediation": "Revoke the token and issue a secure replacement."
    },
    {
      "fingerprint": "91d47ed01d260aff09eb210d96eb7973fd1e715c:scripts/security-automation/tests/secrets.yml:generic-api-key:3",
      "rule": "generic-api-key",
      "description": "Detected a Generic API Key, potentially exposing access to various services and sensitive operations.",
      "file": "scripts/security-automation/tests/secrets.yml",
      "line": 3,
      "commit": "91d47ed01d260aff09eb210d96eb7973fd1e715c",
      "entropy": 3.7219281,
      "confidence": 60,
      "remediation": "Revoke the token and issue a secure replacement."
    },
    {
      "fingerprint": "91d47ed01d260aff09eb210d96eb7973fd1e715c:scripts/security-automation/tests/secrets.yml:hardcoded-password:2",
      "rule": "hardcoded-password",
      "description": "Hardcoded password detected",
      "file": "scripts/security-automation/tests/secrets.yml",
      "line": 2,
      "commit": "91d47ed01d260aff09eb210d96eb7973fd1e715c",
      "entropy": 3.787144,
      "confidence": 80,
      "remediation": "Reset the password and use a secrets manager."
    }
  ]
}

```

---
---
### 2. Pipeline Security

The pipeline integrates automated security scanning to identify vulnerabilities early in the software development lifecycle, following the **shift-left security** principle. Three security controls are implemented using open-source tools.


Implemented Security Scanners

| Security control | Tool | Implementation |
|---|---|---|
| Secrets detection | Gitleaks | Scans available Git history for exposed credentials, passwords, API keys and tokens. Supports custom detection rules, confidence scoring, approved exceptions and remediation recommendations. The engine uses built-in capablities of `gitleaks` and employs the `.gitleaks.toml` file to include the detection of passwords with low entropy. The passwords in the test files went undetected hence the decision to add their rule in the `.toml` file.|
| Static Application Security Testing (SAST) | Semgrep CE | Analyzes application source code using the `p/security-audit` ruleset to identify insecure coding practices and potential vulnerabilities, including injection and insecure cryptography. |
| Software Composition Analysis (SCA) | Trivy | Scans supported application dependencies for known vulnerabilities, including direct and transitive dependencies where resolvable. Reports CVEs, severity levels and available fixes. |


#### A. Supporting security mechanisms

- **Automated execution:** Security scans are triggered on Git pushes and pull requests.
- **Parallel scanning:** Independent scanning jobs provide security feedback within a single pipeline execution to reduce time needed for the run.
- **Security reporting:** JSON reports are retained as GitHub Actions artifacts for investigation and remediation.
- **Severity-based enforcement:** The shared Python script `scripts/security-automation/findings-handler.py` aggregates SAST and SCA findings by severity and applies security thresholds.
- **Fail-closed enforcement:** Scanner execution and report evaluation failures block the security gate.
- **Least privilege:** The pipeline uses read-only repository permissions and disables persistent checkout credentials.


#### B. Security quality gates

Security quality gates enforce predefined security requirements before code is approved for further progression through the CI/CD pipeline. Below are defined security thresholds:

| Finding classification | Action | Pipeline behaviour |
|---|---|---|
| Unresolved secret | FAIL | Block |
| Critical severity | FAIL | Block |
| High severity | FAIL | Block |
| Medium severity | WARN | Continue |
| Low severity | WARN | Continue |
| Unknown severity | WARN | Continue and investigate |
| No findings | PASS | Continue |
| Scanner or evaluation error | ERROR | Block |


Semgrep's `ERROR`, `WARNING` and `INFO` finding severity labels are mapped to HIGH, MEDIUM and LOW respectively for policy enforcement. These are internal policy mappings, not equivalent CVSS ratings. A scanner execution error is distinct from a finding with an `ERROR` severity label.

### Quality gate execution flow

```mermaid
flowchart TD
    A[Git push or pull request] --> B[Gitleaks]
    A --> C[Semgrep]
    A --> D[Trivy]
    B --> E[Secrets policy evaluation]
    C --> F[Python severity evaluator]
    D --> F
    E --> G[Consolidated Security Gate]
    F --> G
    G -->|All required jobs successful| H[PASS: eligible to proceed]
    G -->|Any required job unsuccessful| I[FAIL: block progression]
```

The individual scanners generate JSON reports. Gitleaks blocks any unresolved secret, while the shared Python evaluator `findings-handler.py` counts SAST and SCA findings (totals for each severity) to decide on the output for each scan.

for the Security gate to decide on the overall pipeline performance.

| Logical security status | Exit code | GitHub Actions job result |
|---|---:|---|
| PASS | 0 | `success` |
| WARN | 0 | `success` with warning annotations |
| FAIL | 1 | `failure` |
| ERROR | 2 | `failure` |


The consolidated security gate evaluates the result for each required scanning job. It passes only when all required jobs return `success`; failed, skipped or cancelled required jobs are not accepted. The gate receives job statuses, not individual severity counts.


---
---
### 3. Container Security

#### Objective

Containerizing the frontend and backend applications following security best practices, reducing the container attack surface, restricting runtime privileges and integrating vulnerability assessments into the CI/CD pipeline.


| Security control | Implementation and rationale |
|---|---|
| Multi-stage builds | Separate build and runtime environments to exclude unnecessary build tools, source files and development dependencies from the final images. |
| Minimal base images | Use Distroless Java 17 for the backend and Node.js 22 Alpine for the frontend to reduce unnecessary packages and the attack surface. NB: The frontend image requires shell, distroless failed the containerization. |
| Non-root execution | Explicitly configure UID and GID `65532` to restrict runtime privileges. |
| File ownership and permissions | Configure root-owned application artifacts and read-only permissions on the backend JAR to restrict modification by application processes. |
| Restricted build context | Use an allowlist-based `.dockerignore` to exclude unnecessary files, Git history, security reports and selected potentially sensitive files from the build context. |
| Dependency management | Use Maven for Java dependencies, `npm ci` for lock-file-based JavaScript dependency installation, and explicit version pinning for the `serve` runtime web server. |
| Container vulnerability scanning | Use Trivy to identify known vulnerabilities in supported operating system packages and application dependencies within both runtime images. |


#### Runtime Security Controls

Docker Compose provides additional security restrictions through the following configurations:

| Security control | Configuration | Purpose |
|---|---|---|
| Non-root execution | `user: "65532:65532"` | Enforce a restricted runtime identity. |
| Read-only filesystem | `read_only: true` | Prevent modification of the container root filesystem. |
| Capability restrictions | `cap_drop: [ALL]` | Remove Linux capabilities. |
| Privilege escalation prevention | `no-new-privileges:true` | Prevent processes from acquiring additional privileges through execution. |
| Privileged mode restriction | `privileged: false` | Prevent privileged container execution. |
| Temporary storage restrictions | `tmpfs`, `nosuid`, `nodev`, `noexec` where applicable | Provide controlled writable storage. |
| Resource restrictions | CPU, memory and PID limits | Reduce the risk of resource exhaustion. |
| Network exposure | Localhost port binding (`127.0.0.1`) | Restrict published application ports to the local host. |
| Database hardening | `SPRING_H2_CONSOLE_ENABLED: "false"` | Disable unnecessary H2 database administration access. |


#### Automated Security Assessment

The proposed CI/CD implementation builds and scans both images images within the same GitHub Actions job. This ensures Trivy can access the locally built images without requiring an external container registry. Scans are restricted to the local Docker image store. Vulnerability reports are generated in JSON format for automated evaluation and retained as pipeline artifacts.

#### ***Important To Note***
- The scanner is at the image-level instead of container-level to catch vulnerabilities on the backed image before the containers are instantiated.
- This serves the purpose of scanning vulnerabilities as the containers are not deployed/hosted at a different platform but just locally in the GitHub Runner for the purpose of this assessment.
- The image scanner uses `trivy` and reports only on `CRITICAL` and `HIGH` findings, and if any is picked up it fails the pipeline stage. 
- This implementation is due to time constraints. Instead of passing the image/container scanning reports through the `findings-handler` function as per the request in `Block 2`,
- This section uses the `CRITICAL` and `HIGH` findings to decide on the success/failure of the stage.


---
---

### 4. Infrastructure as Code Security

***Chosen IaC Tool : CloudFormation***

The implementation on this performs and demonstrate the following:

AWS CloudFormation is used to define and provision AWS infrastructure through a declarative YAML template.

The template `(infrastructure/main.yml)` defines an S3 bucket with encryption, public access restrictions, versioning and resource retention.

A sensitive parameter value is managed through GitHub Actions Secrets and can be injected into the CloudFormation template at deployment using `--parameter-overrides`. This prevents hardcoding values in the repository.

The template file is to be deployed in AWS, and the Authentication to AWS is handled through GitHub OIDC, eliminating the need to store long-lived AWS access credentials.


***IaC Security Scanning***

`Trivy` performs configuration scanning against the CloudFormation template using its built-in security checks to identify infrastructure misconfigurations before deployment.

`HIGH` and `CRITICAL` findings fail the scanning stage. Findings are generated in JSON format and retained as pipeline artifacts for investigation and remediation.


***Policy Validation***

CloudFormation Guard evaluates the CloudFormation template against custom policies defined in `scripts/security-automation/cloudformation.guard`.


The defined policies cover the following security and compliance requirements:


| Policy ID | Policy | Validation Requirement |
|---|---|---|
| POL-001 | S3 Encryption | Requires encryption using `AES256` or `aws:kms`. |
| POL-002 | S3 Public Access | Requires all four public access restrictions to be enabled. |
| POL-003 | S3 Versioning | Requires bucket versioning to be enabled. |
| POL-004 | Sensitive Parameter Protection | Requires `NoEcho: true`, no default value and a minimum length constraint of 16 characters or greater. |
| POL-005 | Secret Reference | Requires Secrets Manager resources to reference `ApplicationSecretValue` instead of hardcoding secret values. |


***Secrets Management***

- AWS Authentication is via OIDC

- The CloudFormation template has a parameter that can be read in and passed in furing deployment from the GitHub Actions Secrets


***Policy Validation Examples***

The existing CFN-GUARD policies produced this output:

```json
{
  "name": "/home/runner/work/devsecops-assessment-sinazo/devsecops-assessment-sinazo/infrastructure/cloudformation.yml",
  "metadata": {},
  "status": "PASS",
  "not_compliant": [],
  "not_applicable": [],
  "compliant": [
    "s3_encryption",
    "s3_public_access",
    "s3_versioning",
    "secret_parameter_protection",
    "secret_reference"
  ]
}
```