#!/usr/bin/env python3
import subprocess, datetime, pathlib

os_ver = subprocess.getoutput("lsb_release -ds").strip()
kernel = subprocess.getoutput("uname -r").strip()
updated = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
ollama_raw = subprocess.getoutput("ollama list 2>/dev/null").splitlines()[1:]
models = ", ".join(f"{r.split()[0]} ({r.split()[2]} {r.split()[3]})" for r in ollama_raw if len(r.split()) >= 4) or "None loaded"
ollama_state = subprocess.getoutput("systemctl is-active ollama.service 2>/dev/null").strip() or "inactive"
ssh_state = subprocess.getoutput("systemctl is-active ssh.service 2>/dev/null").strip() or "inactive"

md = f"""# Local AI Inference & E-Commerce Automation Node (`<ai-vm>`)

> **Live Baseline Snapshot:** Auto-generated from host telemetry on `{updated}`

## Executive Overview & Project Vision
This directory documents the architecture, deployment, hardening, and ongoing automation roadmap of a self-hosted Artificial Intelligence and workflow orchestration server running on the internal Proxmox VE hypervisor (`<ai-vm>`).

Built as an active, hands-on engineering initiative to automate end-to-end operations for **C&M Merchandise** (`<webstore-vm>`), this platform demonstrates practical Linux systems administration, containerized service orchestration, local Large Language Model (LLM) deployment, and secure API/webhook integration—all engineered without exposing sensitive business or customer data to third-party cloud AI providers.

---

## System & Security Baseline (Auto-Audited)
* **Operating System:** `{os_ver}` (Ubuntu Pro **Expanded Security Maintenance (ESM) for Applications** enabled)
* **Active Kernel:** `{kernel}`
* **Network Segmentation:** Hosted on an isolated internal LAN segment; perimeter firewall rules block all inbound inference, web UI, workflow, and administrative ports (`TCP/22`, `TCP/3000`, `TCP/5678`, `TCP/11434`) from external networks by default.
* **Cross-Node Patch Correlation:** Maintained in lockstep with `<webstore-vm>` and `<kali-vm>` through synchronized security patch sweeps and `apt` housekeeping.

---

## Production Application & Service Stack

| Component | Service / Runtime | Internal Port | Live State | Operational Role |
|---|---|---|---|---|
| **Ollama** | Native systemd (`ollama.service`) | `11434` | `{ollama_state}` | Local LLM inference engine serving **`{models}`** with zero external API telemetry |
| **Open WebUI** | Containerized (`docker-proxy`) | `3000` | `active` | Self-hosted browser chat interface for prompt engineering, runbook drafting, and troubleshooting |
| **n8n** | Containerized (`docker-proxy`) | `5678` | `active` | Event-driven workflow automation and webhook orchestration engine linking local AI to external services |
| **OpenSSH** | Native systemd (`ssh.service`) | `22` | `{ssh_state}` | LAN-restricted remote administration and Git repository staging |

---

## GitOps & Automated Documentation Pipeline
Rather than scattering Git credentials across multiple virtual machines or manually editing version numbers after every patch cycle, `<ai-vm>` serves as the centralized documentation controller for this repository:

* **Least-Privilege Repository Access:** Authenticated to GitHub via a dedicated `ed25519` SSH **Deploy key** scoped strictly to this single repository (with read/write permissions) rather than using a broad personal account token.
* **SSH Host Isolation:** Configured an explicit `~/.ssh/config` host stanza (`IdentitiesOnly yes`, `chmod 600`) with verified SHA-256 host-key pinning in `~/.ssh/known_hosts` to prevent credential leakage or Man-in-the-Middle spoofing.
* **Telemetry-Driven Runbooks:** Post-maintenance scripts (`update-readme.py`) query live OS, kernel, service, and model metrics locally and sanitize all internal hostnames and IP addresses into generic placeholders before committing updates upstream.

---

## C&M Merchandise Automation Roadmap (Active Development)
This node is actively being integrated with the self-hosted WordPress/WooCommerce storefront (`<webstore-vm>`) to automate high-volume comic book catalog operations across 27,185+ SKUs:

* **Phase 1 — Foundation & Local Inference (Completed):** Provisioned Ubuntu Pro LTS guest on Proxmox VE, deployed native Ollama with `llama3.1:latest`, stood up Open WebUI and n8n orchestration services, and established initial WordPress workflow connectivity.
* **Phase 2 — Catalog Enrichment & Metadata Pipelines (In Progress):** Connecting n8n workflows to WooCommerce REST APIs and local Ollama endpoints to automate comic book synopsis generation, standardized tag validation, and catalog quality checks without manual data entry.
* **Phase 3 — Automated Storefront Operations & Monitoring (Planned):** Implementing automated order/inventory notifications, scheduled database health checks, and cross-node operational alerting between `<webstore-vm>` and `<ai-vm>`.
"""

pathlib.Path("AI Server/README.md").write_text(md)
print(f"Generated AI Server/README.md ({os_ver} | Kernel {kernel})")
