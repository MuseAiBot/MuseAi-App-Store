<div align="center">
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:7c5cfc,100:f472b6&height=180&section=header&text=MuseAi-App-Store&fontSize=42&fontColor=ffffff&animation=fadeIn" alt="MuseAi-App-Store banner" />
# MuseAi-App-Store
> Muse AI App Store A static, owner-published storefront for small AI apps distributed through GitHub Releases. There is no application backend: the storefront is HTML/CSS/JavaScript, catalog data is JSON, and access is controlled by the private GitHub packages repository.
![Muse AI](https://img.shields.io/badge/Muse%20AI-7c5cfc?style=for-the-badge)
![museai](https://img.shields.io/badge/museai-7c5cfc?style=flat-square)
![FedPromptly](https://img.shields.io/badge/FedPromptly-fedpromptly.com-ff7a59?style=flat-square)
</div>
---

![MuseAi](docs/header.png)

# Muse AI App Store

<img width="2560" height="1440" alt="05_geometric_topdown" src="https://github.com/user-attachments/assets/91731059-ecf5-48fd-baa2-e5c98934af5a" />

A static, owner-published storefront for small AI apps distributed through GitHub Releases. There is no application backend: the storefront is HTML/CSS/JavaScript, catalog data is JSON, and access is controlled by the private GitHub packages repository.

## Rules at a glance
- Only the owner publishes public listings and releases.
- Muse attribution, a checksum, a signature reference, and a review record are required for every release.
- Windows and Android are the supported client targets.
- Store payments are PayPal and Stripe only. Support links never grant store access.
- The scanner is a filter, not a guarantee. Users must inspect permissions and verify hashes.

## Run locally
Serve the repository root with any static server, for example `python3 -m http.server 4173 --directory storefront` and open `http://localhost:4173/`.

## Repository map
- `storefront/` — static web UI.
- `catalog/` — public listing index and listing records.
- `agent/` — machine-readable discovery and terms.
- `muse-ai-app-packages/` — private release artifacts.
- `muse-ai-store-operations/` — private owner records and queues.
- `tools/` — deterministic validators and release helpers.

This repository contains no real credentials, private keys, or payment-card data.
