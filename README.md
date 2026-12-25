# Swynex DevOps Internship – Task 03
## Containerize Demo: Docker-Based CSV Validator

## 1. Project Overview

This project demonstrates how to containerize a Python-based CSV validation application using Docker.

The application validates a synthetic delivery-pipeline dataset containing 24 records and five fields. It checks the CSV structure, required values, and duration constraints.

**Project type:** DevOps Internship – Task 03

**Environment:** Local development / practice sandbox
**Container:** Docker
**Application:** Python 3.12
## 2. Objectives

- Build a Docker image for a Python application.
- Run the application using a non-root Linux user.
- Configure the application using environment variables.
- Validate CSV input files inside a Docker container.
- Test normal, empty, and invalid input scenarios.
- Record expected and observed validation results.

## 3. Tools and Technologies

| Tool | Purpose |
|---|---|
| Docker Desktop | Container runtime |
| Python 3.12 | CSV validation application |
| PowerShell | Commands and testing |
| Visual Studio Code | Code editing |
| Git | Version control |

## 4. Project Architecture

```text
Original CSV Input
       |
       v
data/original/
       |
       v
Working CSV Copy
       |
       v
data/working/working-output.csv
       |
       v
Python CSV Validator
       |
       v
Docker Image
       |
       v
Docker Container
       |
       v
Validation Result (PASS / FAIL)
```

## 5. Project Structure

```text
swynex-devops-task-03/
│
├── data/
│   ├── original/
│   │   ├── practice-data.csv
│   │   └── data-dictionary.csv
│   │
│   └── working/
│       └── working-output.csv
│
├── scripts/
│   └── validate_csv.py
│
├── tests/
│   └── inputs/
│       ├── empty.csv
│       └── invalid.csv
│
├── Dockerfile
├── .dockerignore
├── .env.example
├── data-dictionary.csv
├── practice-data.csv
├── validation-template.csv
└── README.md
```

## 6. Dataset and Validation Rules

The project uses synthetic practice data only.

| Field | Description | Validation |
|---|---|---|
| run_id | Synthetic identifier | Required text |
| stage | Processing stage | Required text |
| status | Record status | Required text |
| duration_seconds | Duration in seconds | Non-negative integer |
| version | Version label | Required text |

Missing values are rejected rather than silently replaced.

## 7. Docker Configuration

The Dockerfile uses:

- Python 3.12 slim base image.
- Dedicated Linux user named `appuser`.
- Application directory `/app`.
- Environment variable `INPUT_FILE`.
- Non-root execution using `USER appuser`.

### Build Docker Image

```powershell
docker build -t swynex-task03-validator:1.0 .
```

### Run Container

```powershell
docker run --rm swynex-task03-validator:1.0
```

Expected output:

```text
PASS: CSV validation successful.
Records validated: 24
```

## 8. Non-Root Container Verification

Command:

```powershell
docker run --rm --entrypoint id swynex-task03-validator:1.0
```

Observed output:

```text
uid=1000(appuser) gid=1000(appuser) groups=1000(appuser)
```

This confirms the application container runs as a non-root user.

## 9. Environment Configuration

The `.env.example` file contains:

```text
INPUT_FILE=data/working/working-output.csv
PYTHONDONTWRITEBYTECODE=1
PYTHONUNBUFFERED=1
```

Environment configuration can be tested with:

```powershell
docker run --rm --env-file .env.example --entrypoint printenv swynex-task03-validator:1.0
```

The input path can also be overridden using `-e INPUT_FILE=...`.

## 10. Validation Test Results

Three test cases were executed inside Docker.

| Test ID | Test Case | Expected Result | Observed Result | Status |
|---|---|---|---|---|
| T01 | Normal input | Accept 24 valid records | Validation successful; 24 records | PASS |
| T02 | Empty input | Reject empty CSV | CSV file is empty | PASS |
| T03 | Negative duration | Reject negative duration | Negative duration rejected in row 2 | PASS |

The T02 and T03 application outputs intentionally contain `FAIL`. These are successful negative tests because the validator correctly rejected invalid input.

Detailed results are recorded in `validation-template.csv`.

## 11. Assumptions and Limitations

### Assumptions

- Input data is synthetic and intended for practice.
- CSV headers must match the five expected fields exactly.
- All five fields must contain non-empty values.
- `duration_seconds` must be a non-negative integer.
- Original input files are preserved separately from working copies.

### Limitations

- This is a local Docker demonstration, not a production service.
- It does not connect to a real delivery platform or external database.
- It does not validate every possible stage, status, or version value.
- It does not provide a web interface or API.
- Docker image is built for local practice and has not been deployed to a cloud platform.

## 12. Security Considerations

- The application runs as a non-root user.
- No credentials, passwords, API keys, or personal information are included.
- `.env.example` contains configuration examples only.
- `.dockerignore` excludes unnecessary files from the Docker build context.
- Test input files are mounted read-only during negative testing.

## 13. Learning Outcomes

Through this project, I practiced:

- Creating a Dockerfile.
- Building and running Docker images.
- Running containers with a non-root user.
- Passing environment variables to containers.
- Mounting local files into containers.
- Testing application behavior with valid and invalid CSV files.
- Recording test evidence and documenting results.

## 14. Conclusion

Successfully containerized a Python CSV validation application using Docker. Verified normal input processing, empty input rejection, negative-duration rejection, environment configuration, and non-root container execution.

**Project Status:** Three validation test cases passed.

**Disclaimer:** This project is for educational and internship practice purposes only. All dataset records are synthetic.