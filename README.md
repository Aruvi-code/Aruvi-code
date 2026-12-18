<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg" />
    <img alt="Anbaruvi B — AI Engineer" src="./assets/header-dark.svg" width="100%" />
  </picture>

  <br /><br />

  <a href="https://www.linkedin.com/in/anbaruvi-b-356a37385">
    <img src="https://img.shields.io/badge/LinkedIn-Anbaruvi%20B-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
  </a>
  <a href="mailto:anbaruvibalachandar@gmail.com">
    <img src="https://img.shields.io/badge/Email-anbaruvibalachandar%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" />
  </a>
  <a href="https://x.com/AnbaruviB">
    <img src="https://img.shields.io/badge/X-@AnbaruviB-0F172A?style=for-the-badge&logo=x&logoColor=white" alt="X (Twitter)" />
  </a>
  <a href="https://github.com/Aruvi-code?tab=repositories">
    <img src="https://img.shields.io/badge/GitHub-Aruvi--code-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" />
  </a>
  <img src="https://komarev.com/ghpvc/?username=Aruvi-code&style=for-the-badge&color=0284C7&label=PROFILE+VIEWS" alt="Profile Views" />
</div>

<br />

## Executive Profile

I am an **AI & Data Science Engineer** at **Arasu Engineering College, Kumbakonam**, focused on taking computer vision and multi-modal deep learning systems out of notebooks and into **low-latency, security-hardened production backends**.

<table>
  <tr>
    <td width="33%" valign="top">
      <strong>Applied Computer Vision</strong><br />
      <sub>Multi-frame RGB liveness verification, 512D facial + periocular feature extraction, and real-time YOLOv8 tracking.</sub>
    </td>
    <td width="33%" valign="top">
      <strong>Multi-Modal Sensor Fusion</strong><br />
      <sub>Correlating visual streams with 521-class YAMNet acoustic inference using weighted late-fusion decision matrices.</sub>
    </td>
    <td width="33%" valign="top">
      <strong>Security-First Backends</strong><br />
      <sub>In-RAM frame disposal, AES-256 authenticated biometric vaults, ACID-safe SQL ledgers, and Dockerized FastAPI services.</sub>
    </td>
  </tr>
</table>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/architecture-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/architecture-light.svg" />
    <img alt="Engineering Pillars Blueprint" src="./assets/architecture-dark.svg" width="100%" />
  </picture>
</div>

---

## Flagship Engineering Case Studies

### 1. [iPAY — Contactless Dual-Signal Biometric Payment Engine](https://github.com/Aruvi-code/ipay)
> *Phone-free, card-free, sub-3-second biometric checkout on standard RGB cameras — zero specialized depth sensors.*

| Dimension | Engineering Implementation |
| :--- | :--- |
| **Biometric Pipeline** | Extracts **512-dimensional normalized facial + periocular descriptors** matched via cosine similarity directly in RAM. |
| **Anti-Spoof Liveness** | Enforces a **multi-frame blink & micro-motion liveness gate** across WebRTC camera bursts to reject printed photos and screen-replay attacks. |
| **Privacy & Vault** | Zero raw camera frames persisted to disk; templates are encrypted with **AES-256-GCM / authenticated symmetric encryption** before SQLite storage. |
| **Settlement & QA** | **Intent-locked checkout** requiring explicit merchant-amount confirmation, backed by an **ACID wallet ledger** and automated `Pytest` + `TestClient` suite. |
| **Stack** | `Python 3.11+` · `FastAPI` · `OpenCV` · `NumPy` · `Cryptography` · `SQLite` · `WebRTC` · `Pytest` |

<br />

### 2. [SurveilX — Multi-Modal Threat Intelligence & Late-Fusion Command Center](https://github.com/Aruvi-code/SurveilX)
> *360° tactical surveillance platform correlating computer vision and acoustic anomaly detection to eliminate single-sensor false alarms.*

| Dimension | Engineering Implementation |
| :--- | :--- |
| **Vision Engine** | **Ultralytics YOLOv8 + OpenCV** handling real-time object tracking, persistent ID loitering detection, and camera-tamper/blackout analytics. |
| **Audio Engine** | **TensorFlow Hub YAMNet + Librosa** continuously classifying **521+ environmental sound classes** (glass breaking, shouting, screaming). |
| **Late-Fusion Core** | Weighted **Vision (0.6) + Audio (0.4)** cognitive decision matrix escalating high-confidence multi-modal threats to critical alerts with AI voice warnings. |
| **Deployment** | Async FastAPI server with `aiofiles` forensic evidence logging, version-locked `Pydantic` models, and containerized **Docker** deployment. |
| **Stack** | `Python 3.11` · `FastAPI` · `YOLOv8` · `TensorFlow` · `YAMNet` · `Librosa` · `OpenCV` · `Docker` |

<br />

### 3. [QuickFix — Multi-Role Home Services Booking Platform](https://github.com/Aruvi-code/Quickfix)
> *Production-structured relational web platform connecting customers, verified service providers, and platform administrators.*

| Dimension | Engineering Implementation |
| :--- | :--- |
| **Architecture** | Modular **Flask + MySQL** MVC architecture with environment-based configuration, schema migrations (`alter_schema.sql`), and seeded service catalogs. |
| **Role-Based Portals** | Dedicated **User**, **Provider**, and **Admin** dashboards with `Werkzeug`-hashed authentication, booking lifecycle tracking, notifications, and reviews. |
| **Stack** | `Python` · `Flask 3.0` · `MySQL` · `Jinja2` · `Werkzeug` · `HTML5` · `CSS3` |

---

## Tech Radar & Engineering Stack

<table>
  <tr>
    <td width="24%"><strong>AI, Vision &amp; Audio</strong></td>
    <td>
      <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
      <img src="https://img.shields.io/badge/YOLOv8-FF4B11?style=flat-square&logo=ultralytics&logoColor=white" alt="YOLOv8" />
      <img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=flat-square&logo=tensorflow&logoColor=white" alt="TensorFlow" />
      <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white" alt="OpenCV" />
      <img src="https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white" alt="NumPy" />
      <img src="https://img.shields.io/badge/YAMNet%20%2F%20Librosa-0284C7?style=flat-square" alt="YAMNet and Librosa" />
    </td>
  </tr>
  <tr>
    <td><strong>Backend &amp; Real-Time Web</strong></td>
    <td>
      <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" />
      <img src="https://img.shields.io/badge/Flask-0F172A?style=flat-square&logo=flask&logoColor=white" alt="Flask" />
      <img src="https://img.shields.io/badge/Uvicorn-499848?style=flat-square&logo=uvicorn&logoColor=white" alt="Uvicorn" />
      <img src="https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white" alt="Pydantic" />
      <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black" alt="JavaScript" />
      <img src="https://img.shields.io/badge/WebRTC-333333?style=flat-square&logo=webrtc&logoColor=white" alt="WebRTC" />
    </td>
  </tr>
  <tr>
    <td><strong>Data, Security &amp; Ops</strong></td>
    <td>
      <img src="https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white" alt="MySQL" />
      <img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white" alt="SQLite" />
      <img src="https://img.shields.io/badge/AES--256%20Crypto-1E293B?style=flat-square" alt="AES-256 Cryptography" />
      <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker" />
      <img src="https://img.shields.io/badge/Pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="Pytest" />
      <img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions" />
    </td>
  </tr>
</table>

---

## Live Repository Index *(Auto-Updated)*

<!-- REPO-LIST:START -->
| Repository | Domain & Summary | Primary Stack | Stars | Updated |
| :--- | :--- | :---: | :---: | :---: |
| [**ipay**](https://github.com/Aruvi-code/ipay) | Contactless dual-signal RGB biometric payment system with multi-frame anti-spoof liveness verification, intent-locked checkout, and AES-256-GCM encrypted embedding storage. | `Python` | 0 | `2026-12-18` |
| [**SurveilX**](https://github.com/Aruvi-code/SurveilX) | 🛡️ AI-powered multi-modal security system fusing real-time computer vision (YOLOv8) with acoustic anomaly detection (YAMNet) | `Python` | 0 | `2026-10-31` |
| [**Quickfix**](https://github.com/Aruvi-code/Quickfix) | Flask + MySQL home services booking platform with user, provider and admin dashboards | `HTML` | 0 | `2026-10-18` |

<sub>Auto-synced with GitHub API on `2026-12-18 05:30 UTC`</sub>
<!-- REPO-LIST:END -->

---

## Engineering Telemetry & Activity

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/telemetry-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/telemetry-light.svg" />
    <img alt="GitHub Telemetry" src="./assets/telemetry-dark.svg" width="100%" />
  </picture>

  <br /><br />

  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Aruvi-code/Aruvi-code/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Aruvi-code/Aruvi-code/output/github-contribution-grid-snake.svg" />
    <img alt="GitHub Contribution Snake" src="https://raw.githubusercontent.com/Aruvi-code/Aruvi-code/output/github-contribution-grid-snake-dark.svg" width="100%" />
  </picture>

  <br /><br />

  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />
    <img alt="Anbaruvi B Footer" src="./assets/footer-dark.svg" width="100%" />
  </picture>
</div>
