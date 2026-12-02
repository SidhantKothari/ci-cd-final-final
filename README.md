# Counter Service – CI/CD Final Project

**Project name:** Counter REST API Service
**Course:** Coursera – Introduction to CI/CD (Final Project)
**Author:** YOUR NAME

A small Flask REST service that creates, reads, increments and deletes named counters.
It is built, tested and deployed through a complete CI/CD pipeline.

## Pipeline overview

| Stage | Tool | File |
|-------|------|------|
| Lint (flake8) + unit tests (nose) on every push/PR | GitHub Actions | `.github/workflows/workflow.yml` |
| cleanup → git-clone → nose → buildah build → deploy | OpenShift Pipelines (Tekton) | `.tekton/` |

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | Service info |
| GET | `/health` | Health check |
| POST | `/counters/<name>` | Create counter (201 / 409) |
| GET | `/counters/<name>` | Read counter (200 / 404) |
| PUT | `/counters/<name>` | Increment counter |
| DELETE | `/counters/<name>` | Delete counter (204) |

## Run locally

```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
flake8 service
nosetests
gunicorn --bind 0.0.0.0:8080 service:app
```

## Deploy on OpenShift

```bash
oc apply -f .tekton/pvc.yml
oc apply -f .tekton/tasks.yml
oc apply -f .tekton/pipeline.yml
# edit repo-url and namespace in pipelinerun.yml first
oc create -f .tekton/pipelinerun.yml
tkn pipelinerun logs --last -f
oc get pods
oc logs deployment/counter
```
