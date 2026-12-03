## DevSecOps Principles

### Test Cases for Security Automation:

1. Secret Scanning

- The engine could scan, identify and classify the secrets accordingly

2. Scanning multiple files (Added different files with secrets under `/tests`)

- The engine could detect all the 12 secrets exposed in the different file


3. Added a *False Positive* using an excluded sequence of characters `placeholder` assigned to a variable named `password`

- The engine was able to deduce that this is an allowed value for the `password` variable