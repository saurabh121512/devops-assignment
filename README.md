# DevOps Assignment
Small Flask app with `GET /` and `GET /health`, containerized, tested in CI and deployed to Kind.

## Prerequisites
Git, Python 3.13, Docker Desktop, kubectl, Kind.

## Configuration
| Variable | Default | Purpose |
|---|---|---|
| APP_MESSAGE | Hello from DevOps app | Text returned by `/` |
| PORT | 8000 | Container port |

## Run locally and test (PowerShell)
    python -m venv .venv
    .\.venv\Scripts\python -m pip install -r requirements-dev.txt
    .\.venv\Scripts\python -m pytest
    .\.venv\Scripts\python -m flask --app app.main run --port 8000

## Docker
    docker build -t devops-app:1.0 .
    docker run --rm -p 8000:8000 -e APP_MESSAGE="Hello Docker" devops-app:1.0

## Kubernetes (Kind)
    kind create cluster --name devops
    kind load docker-image devops-app:1.0 --name devops
    kubectl apply -f k8s/
    kubectl rollout status deployment/devops-app
    kubectl port-forward service/devops-app 8080:80

Open http://localhost:8080. After a ConfigMap change, run `kubectl rollout restart deployment/devops-app`.

## CI
Pull requests: install, test, build, smoke test. Pushes to `main` also push the image to GHCR, tagged with the commit SHA. Deployment to Kind is manual.

## AWS and operations
See [AWS deployment](docs/aws-deployment.md) and [Linux and networking](docs/linux-networking.md).
