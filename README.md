# 🚀 MLOps Sentiment Classifier Microservice

[![DevOps CI Pipeline](https://github.com/YOUR_GITHUB_USERNAME/mlops-sentiment-microservice/actions/workflows/ci.yml/badge.svg)](https://github.com/YOUR_GITHUB_USERNAME/mlops-sentiment-microservice/actions)
[![Python Version](https://img.shields.io/badge/python-3.10-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110.0-009688.svg)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED.svg)](https://www.docker.com/)

A lightweight, production-ready Machine Learning microservice built with **FastAPI**, fully containerized using **Docker**, and continuously integrated via **GitHub Actions CI/CD**.

---

## 📌 Architecture Overview

This project demonstrates core MLOps and DevOps concepts:
* **Microservice Architecture:** Decoupled NLP Sentiment Classification model exposed via REST API.
* **Continuous Integration (CI):** Automated unit testing and quality gates running on every push to `main`.
* **Containerization:** Portable Docker environment ensuring consistent execution across development and production.

```text
[ Developer Push ] ──► [ GitHub Actions CI ] ──► [ Pytest Execution ] ──► [ Docker Build Verification ]
                                                                                   │
                                                                                   ▼
                                                                     [ Production Ready Container ]
