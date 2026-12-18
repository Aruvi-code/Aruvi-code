<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg" />
    <img alt="Anbaruvi B — AI Engineer" src="./assets/header-dark.svg" width="100%" />
  </picture>

  <br /><br />

  <a href="https://www.linkedin.com/in/anbaruvi-b">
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

## Engineering Profile

AI & Data Science Engineer specializing in **real-time Computer Vision**, **multi-modal sensor fusion**, and **biometric security systems**. I focus on taking deep learning models out of notebooks and into low-latency, privacy-preserving production APIs.

- **Applied AI & Computer Vision:** Designing multi-frame RGB liveness verification, 512D periocular/facial feature pipelines, and real-time `YOLOv8` + `YAMNet` threat-fusion architectures.
- **Security-First Engineering:** In-RAM frame processing with zero raw biometric persistence, `AES-256` authenticated embedding storage, and ACID-safe transactional ledgers.
- **Production Backends:** Building async inference services with `FastAPI`, `Flask`, `Docker`, `MySQL`, and `SQLite`, backed by automated `Pytest` suites.
- **Education:** B.Tech / B.E. in Artificial Intelligence & Data Science — *Arasu Engineering College, Kumbakonam*.

---

## Flagship Systems

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>
        <a href="https://github.com/Aruvi-code/ipay">iPAY — Biometric Payment Engine</a>
      </h3>
      <p>
        <strong>Contactless dual-signal RGB biometric checkout</strong> engineered for phone-free, sub-3-second authorization without specialized depth hardware.
      </p>
      <ul>
        <li><strong>Anti-Spoof Liveness Gate:</strong> Multi-frame blink &amp; micro-motion verification to block printed-photo and screen-replay attacks.</li>
        <li><strong>Privacy-by-Design Vault:</strong> Raw frames stay strictly in RAM; 512D facial + periocular embeddings are encrypted before SQLite persistence.</li>
        <li><strong>Intent-Locked Ledger:</strong> Explicit merchant amount confirmation backed by ACID-safe wallet settlements and automated <code>Pytest</code> coverage.</li>
      </ul>
      <p>
        <code>Python 3.11+</code> <code>FastAPI</code> <code>OpenCV</code> <code>NumPy</code> <code>Cryptography</code> <code>WebRTC</code> <code>SQLite</code>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3>
        <a href="https://github.com/Aruvi-code/SurveilX">SurveilX — Multi-Modal Threat AI</a>
      </h3>
      <p>
        <strong>Tactical security command center</strong> fusing real-time computer vision with acoustic anomaly classification to eliminate single-sensor false positives.
      </p>
      <ul>
        <li><strong>Vision Engine (YOLOv8):</strong> Real-time object tracking, loitering behavioral analytics, and camera-tamper/blackout detection.</li>
        <li><strong>Audio Engine (YAMNet):</strong> Continuous environmental acoustic inference across 521+ sound classes via TensorFlow Hub &amp; <code>Librosa</code>.</li>
        <li><strong>Late-Fusion Threat Core:</strong> Weighted vision-audio correlation engine triggering automated forensic capture &amp; AI voice warnings.</li>
      </ul>
      <p>
        <code>Python 3.11</code> <code>FastAPI</code> <code>YOLOv8</code> <code>TensorFlow</code> <code>YAMNet</code> <code>OpenCV</code> <code>Docker</code>
      </p>
    </td>
  </tr>
  <tr>
    <td colspan="2" valign="top">
      <h3>
        <a href="https://github.com/Aruvi-code/Quickfix">QuickFix — Full-Stack Home Services Platform</a>
      </h3>
      <p>
        <strong>Multi-role service booking marketplace</strong> built with <code>Flask</code> and <code>MySQL</code>, featuring isolated <strong>User</strong>, <strong>Provider</strong>, and <strong>Admin</strong> dashboards, hashed authentication, job lifecycle state management, in-app notifications, and post-completion ratings.
      </p>
      <p>
        <code>Python</code> <code>Flask</code> <code>MySQL</code> <code>Jinja2</code> <code>Werkzeug</code> <code>HTML5</code> <code>CSS3</code>
      </p>
    </td>
  </tr>
</table>

---

## Core Tech Stack

<table>
  <tr>
    <td width="22%"><strong>AI &amp; Computer Vision</strong></td>
    <td>
      <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
      <img src="https://img.shields.io/badge/YOLOv8-FF4B11?style=flat-square&logo=ultralytics&logoColor=white" alt="YOLOv8" />
      <img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=flat-square&logo=tensorflow&logoColor=white" alt="TensorFlow" />
      <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white" alt="OpenCV" />
      <img src="https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white" alt="NumPy" />
      <img src="https://img.shields.io/badge/YAMNet%20%2F%20Librosa-0EA5E9?style=flat-square" alt="YAMNet and Librosa" />
    </td>
  </tr>
  <tr>
    <td><strong>Backend &amp; Web</strong></td>
    <td>
      <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" />
      <img src="https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white" alt="Flask" />
      <img src="https://img.shields.io/badge/Uvicorn-499848?style=flat-square" alt="Uvicorn" />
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

<sub>Auto-synced with GitHub API on `2026-12-18 05:06 UTC`</sub>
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
