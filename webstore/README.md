# Production E-Commerce Storefront & Catalog Node (`<webstore-vm>`)

> **Live Baseline Snapshot:** Auto-generated via LAN SSH telemetry on `2026-12-25 10:48 UTC`

## Executive Overview & Operational Role
This directory documents the infrastructure baseline, patch management, and high-volume catalog operations of the self-hosted WordPress/WooCommerce storefront (`<webstore-vm>`) running on the internal Proxmox VE hypervisor for **C&M Merchandise**.

---

## System & Service Baseline (Auto-Audited)
* **Operating System:** `Ubuntu 26.04.1 LTS` (Ubuntu Pro **Expanded Security Maintenance (ESM) for Applications** enabled)
* **Active Kernel:** `7.0.0-56-generic`
* **Web Server:** Apache (`apache2.service` — `active`)
* **Database Engine:** MariaDB (`mariadb.service` — `active`)
* **Remote Administration:** OpenSSH (`ssh.service` — `active`), restricted strictly to internal LAN management traffic.
* **Session Resilience:** Configured with `tmux` for disconnect-resistant administrative sessions.

---

## Maintenance & Operations Logs
* [`2026-11-28-catalog-import-and-patch-audit.md`](./2026-11-28-catalog-import-and-patch-audit.md) — Master Catalog Import Completion & Security Patch Audit (`<webstore-vm>`)
* [`2026-12-01-clz-cover-recovery-and-image-linking.md`](./2026-12-01-clz-cover-recovery-and-image-linking.md) — Engineering Runbook: Automated Comic Cover Recovery & WP-CLI Bulk Image Linking
* [`2026-12-24-cloudflare-tunnel-and-waf.md`](./2026-12-24-cloudflare-tunnel-and-waf.md) — Cloudflare Tunnel Setup & WAF Hardening (`candmmerchandise.com`)
* [`tmux-session-persistence.md`](./tmux-session-persistence.md) — Terminal Session Persistence with `tmux` (`<webstore-vm>`)
* [`woocommerce-rest-api-header-auth-pipeline.md`](./woocommerce-rest-api-header-auth-pipeline.md) — Runbook: WooCommerce REST API Header Auth & n8n + Ollama Staging Pipeline
