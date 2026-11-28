# Local AI Inference & E-Commerce Automation Node (`<ai-vm>`)

## Executive Overview & Project Vision
This directory documents the architecture, deployment, hardening, and ongoing automation roadmap of a self-hosted Artificial Intelligence and workflow orchestration server running on the internal Proxmox VE hypervisor (`<ai-vm>`).

Built as an active, hands-on engineering initiative to automate end-to-end operations for **C&M Merchandise** (`<webstore-vm>`), this platform demonstrates practical Linux systems administration, containerized service orchestration, local Large Language Model (LLM) deployment, and secure API/webhook integration—all engineered without exposing sensitive business or customer data to third-party cloud AI providers.

---

## System & Security Baseline
* **Operating System:** Ubuntu 26.04.1 LTS (`7.0.0-44-generic`) with Ubuntu Pro **Expanded Security Maintenance (ESM) for Applications** enabled.
* **Network Segmentation:** Hosted on an isolated internal LAN segment; perimeter firewall rules block all inbound inference, web UI, workflow, and administrative ports (`TCP/22`, `TCP/3000`, `TCP/5678`, `TCP/11434`) from external networks by default.
* **Cross-Node Patch Correlation:** Maintained in lockstep with `<webstore-vm>` and `<kali-vm>` through synchronized Ubuntu LTS security patch sweeps and `apt` housekeeping.

---

## Production Application & Service Stack

| Component | Service / Runtime | Internal Port | Operational Role |
|---|---|---|---|
| **Ollama** | Native systemd (`ollama.service`) | `11434` | Local LLM inference engine serving **`llama3.1:latest`** (`4.9 GB`) with zero external API telemetry |
| **Open WebUI** | Containerized (`docker-proxy`) | `3000` | Self-hosted browser chat interface for prompt engineering, runbook drafting, and operational troubleshooting |
| **n8n** | Containerized (`docker-proxy`) | `5678` | Event-driven workflow automation and webhook orchestration engine linking local AI inference to external services |
| **OpenSSH** | Native systemd (`ssh.service`) | `22` | LAN-restricted remote administration and Git repository staging |

---

## C&M Merchandise Automation Roadmap (Active Development)
This node is actively being integrated with the self-hosted WordPress/WooCommerce storefront (`<webstore-vm>`) to automate high-volume comic book catalog operations across 27,185+ SKUs:

* **Phase 1 — Foundation & Local Inference (Completed):** Provisioned Ubuntu 26.04.1 LTS Pro guest on Proxmox VE, deployed native Ollama with `llama3.1:latest`, stood up Open WebUI and n8n orchestration services, and established initial WordPress workflow connectivity.
* **Phase 2 — Catalog Enrichment & Metadata Pipelines (In Progress):** Connecting n8n workflows to WooCommerce REST APIs and local Ollama endpoints to automate comic book synopsis generation, standardized tag validation, and catalog quality checks without manual data entry.
* **Phase 3 — Automated Storefront Operations & Monitoring (Planned):** Implementing automated order/inventory notifications, scheduled database health checks, and cross-node operational alerting between `<webstore-vm>` and `<ai-vm>`.

---

## Operational Verification & Maintenance Commands
Routine health and service verification performed over LAN SSH:

```bash
# Verify OS release, active kernel, and ESM patch status
lsb_release -ds && uname -r

# Confirm core inference and SSH services are active
systemctl is-active ollama.service ssh.service

# Audit active listening sockets across native and containerized services
sudo ss -tulpn | grep LISTEN

# Verify locally hosted LLM models
ollama list
```

---

## Repository Directory Index
* `README.md` — System architecture, security posture, active service inventory, and C&M Merchandise automation roadmap.
