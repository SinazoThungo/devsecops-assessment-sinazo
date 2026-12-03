## DevSecOps Principles

### Test Cases for Security Automation:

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

