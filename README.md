# URL Shortener

![CI](https://github.com/Viswaltp/url-shortener/actions/workflows/ci.yml/badge.svg)

A small Flask + Redis service, built to practice a full DevOps workflow.

## Run locally

    docker compose up --build

## Endpoints

- POST /shorten: create a short link
- GET /<code>: redirect to the original URL
- GET /stats/<code>: hit counter
- GET /health: health check

## Roadmap

- [x] Flask app and Docker
- [ ] GitHub Actions CI pipeline
- [ ] Terraform for Azure (ACR, AKS)
- [ ] Kubernetes deployment
- [ ] Prometheus and Grafana monitoring
