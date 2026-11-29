# Local AI Inference & Automation Node (`<ai-vm>`)

> **Live Baseline Snapshot:** Auto-generated via centralized GitOps telemetry on `2026-11-29 21:25 UTC`

## Executive Overview & Operational Role
This directory documents the infrastructure baseline, local Large Language Model (LLM) inference stack, workflow automation services, and GitOps automation controller (`<ai-vm>`) running on the internal Proxmox VE hypervisor.

---

## System & AI Stack Baseline (Auto-Audited)
* **Operating System:** `Ubuntu 26.04.1 LTS` (Ubuntu Pro **Expanded Security Maintenance (ESM)** enabled)
* **Active Kernel:** `7.0.0-44-generic`
* **Ollama Inference Engine:** `v0.40.19` (`ollama.service` — `active`)
* **Loaded Local Models:**
  * `llama3.1:latest (4.9 GB)`
* **Open WebUI Frontend:** Container `open-webui` (`running`, mapped to `TCP/3000`)
* **n8n Workflow Automation:** Container `n8n` (`running`, mapped to `TCP/5678`)
* **Remote Administration & GitOps:** OpenSSH (`ssh.service` — `active`) with repository-scoped Deploy key authentication (`IdentitiesOnly yes`) and `tmux` session persistence.

---

## Maintenance & Operations Logs
* [`ai_upgrade.md`](./ai_upgrade.md) — AI Inference & Automation Stack Upgrade (`<ai-vm>`)
* [`clz-woocommerce-enrichment-runbook.md`](./clz-woocommerce-enrichment-runbook.md) — Runbook: C&M Merchandise — CLZ & WooCommerce Plot and Pricing Enrichment Workflow
