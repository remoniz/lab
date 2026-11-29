# Production E-Commerce Storefront & Catalog Node (`<webstore-vm>`)

> **Live Baseline Snapshot:** Auto-generated via LAN SSH telemetry on `2026-11-29 00:16 UTC`

## Executive Overview & Operational Role
This directory documents the infrastructure baseline, patch management, and high-volume catalog operations of the self-hosted WordPress/WooCommerce storefront (`<webstore-vm>`) running on the internal Proxmox VE hypervisor for **C&M Merchandise**.

---

## System & Service Baseline (Auto-Audited)
* **Operating System:** `Ubuntu 26.04.1 LTS` (Ubuntu Pro **Expanded Security Maintenance (ESM) for Applications** enabled)
* **Active Kernel:** `7.0.0-44-generic`
* **Web Server:** Apache (`apache2.service` — `active`)
* **Database Engine:** MariaDB (`mariadb.service` — `active`)
* **Remote Administration:** OpenSSH (`ssh.service` — `active`), restricted strictly to internal LAN management traffic.
* **Session Resilience:** Configured with `tmux` for disconnect-resistant administrative sessions.

---

## Maintenance & Operations Logs
* [`2026-11-28-catalog-import-and-patch-audit.md`](./2026-11-28-catalog-import-and-patch-audit.md) — Completion of 27,185-SKU WooCommerce catalog import (`2,980` created, `24,171` updated, `34` skipped, `0` errors), unattended security patch verification, and 5-package `apt autoremove` cleanup.
* [`tmux-session-persistence.md`](./tmux-session-persistence.md) — Terminal multiplexer deployment for persistent remote administration.
