# Security Assessment & Penetration Testing Workbench (`<kali-vm>`)

> **Live Baseline Snapshot:** Auto-generated via LAN SSH telemetry on `2026-11-29 00:20 UTC`

## Executive Overview & Operational Role
This directory documents the configuration, rolling-release patch hygiene, and defensive/offensive security tooling of an isolated Kali Linux workstation (`<kali-vm>`) running on the internal Proxmox VE hypervisor.

Maintained alongside `<webstore-vm>` and `<ai-vm>`, this node supports internal vulnerability validation, web application security testing, network reconnaissance, and defensive baseline verification across the lab environment.

---

## System & Security Baseline (Auto-Audited)
* **Operating System:** `/bin/sh: 1: Syntax error: Unterminated quoted string`
* **Active Kernel:** `7.2.15+kali-amd64`
* **Remote Administration:** OpenSSH (`ssh.service` — `active`), restricted strictly to internal management LAN traffic with perimeter firewall rules blocking all external inbound access.
* **Session Resilience:** Configured with `tmux` for persistent administrative shells across transient client disconnects.
* **Package Cache Footprint:** `84K	/var/cache/apt/archives` (`/var/cache/apt/archives` purged post-upgrade via `apt autoremove` and `apt clean`).
* **Centralized GitOps Telemetry:** Audited remotely from `<ai-vm>` over key-authenticated LAN SSH (`IdentitiesOnly yes`) with automated hostname and IP sanitization prior to repository commits.

---

## Maintenance & Upgrade Logs
* [`2026-11-28-rolling-upgrade.md`](./2026-11-28-rolling-upgrade.md) — Full rolling-release `apt full-upgrade`, kernel `7.2.15+kali-amd64` transition, 39-package dependency purge, and local package cache verification.
* [`tmux-session-persistence.md`](./tmux-session-persistence.md) — Terminal multiplexer deployment for disconnect-resistant remote administration.
