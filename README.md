# Homelab & Infrastructure Runbooks

> **Repository Status:** Live multi-node telemetry synchronized on `2026-12-25 10:36 UTC`

Technical documentation, security patch logs, SQL maintenance runbooks, and systems administration workflows covering Proxmox VE virtualization, Ubuntu Pro LTS / Kali Linux administration, local LLM automation, and high-volume WooCommerce catalog operations.

---

## Infrastructure Nodes & Runbook Index

### [Local AI Inference & Automation Node (`<ai-vm>`)](./AI%20Server/README.md)
Ubuntu Pro LTS host running native Ollama (`llama3.1:latest`), Open WebUI, n8n workflow orchestration, and centralized GitOps telemetry.

* **Node Overview & Live Baseline:** [`AI Server/README.md`](./AI%20Server/README.md)
* **AI Inference & Automation Stack Upgrade (`<ai-vm>`):** [`AI Server/ai_upgrade.md`](./AI%20Server/ai_upgrade.md)
* **Runbook: C&M Merchandise — CLZ & WooCommerce Plot and Pricing Enrichment Workflow:** [`AI Server/clz-woocommerce-enrichment-runbook.md`](./AI%20Server/clz-woocommerce-enrichment-runbook.md)

### [Production E-Commerce Storefront (`<webstore-vm>`)](./webstore/README.md)
Self-hosted WordPress/WooCommerce storefront managing 27,185+ comic book SKUs for C&M Merchandise on Apache and MariaDB.

* **Node Overview & Live Baseline:** [`webstore/README.md`](./webstore/README.md)
* **Master Catalog Import Completion & Security Patch Audit (`<webstore-vm>`):** [`webstore/2026-11-28-catalog-import-and-patch-audit.md`](./webstore/2026-11-28-catalog-import-and-patch-audit.md)
* **Engineering Runbook: Automated Comic Cover Recovery & WP-CLI Bulk Image Linking:** [`webstore/2026-12-01-clz-cover-recovery-and-image-linking.md`](./webstore/2026-12-01-clz-cover-recovery-and-image-linking.md)
* **Cloudflare Tunnel Setup & WAF Hardening (`candmmerchandise.com`):** [`webstore/2026-12-24-cloudflare-tunnel-and-waf.md`](./webstore/2026-12-24-cloudflare-tunnel-and-waf.md)
* **Terminal Session Persistence with `tmux` (`<webstore-vm>`):** [`webstore/tmux-session-persistence.md`](./webstore/tmux-session-persistence.md)
* **Runbook: WooCommerce REST API Header Auth & n8n + Ollama Staging Pipeline:** [`webstore/woocommerce-rest-api-header-auth-pipeline.md`](./webstore/woocommerce-rest-api-header-auth-pipeline.md)

### [Security Assessment & Penetration Testing Workbench (`<kali-vm>`)](./kali/README.md)
Isolated Kali Linux rolling-release workstation for vulnerability validation, web app testing, and defensive baseline checks.

* **Node Overview & Live Baseline:** [`kali/README.md`](./kali/README.md)
* **Kali Linux Rolling-Release Upgrade & Maintenance Log (`2026-11-28`):** [`kali/2026-11-28-rolling-upgrade.md`](./kali/2026-11-28-rolling-upgrade.md)

### [Database Hardening & Catalog Engineering](./database-maintenance/)
SQL deduplication workflows, post-migration schema auditing, authentication hardening, and bulk catalog locking procedures.

* **Post-Migration MySQL Schema Remediation, Kernel Patching & Storefront Auth Hardening:** [`database-maintenance/post-migration-schema-and-auth-hardening.md`](./database-maintenance/post-migration-schema-and-auth-hardening.md)
* **WooCommerce Duplicate SKU Audit & Cleanup Runbook:** [`database-maintenance/woocommerce-sku-deduplication.md`](./database-maintenance/woocommerce-sku-deduplication.md)

---

## Core Focus Areas
* **Virtualization & Infrastructure:** Proxmox VE hypervisor administration, Ubuntu Pro LTS / Kali Linux VMs, containerized services, and Synology NAS storage.
* **Database & Application Operations:** MariaDB/MySQL performance tuning, query auditing, high-volume WooCommerce catalog management (`27,185+` SKUs), and n8n/Ollama automation workflows.
* **Cybersecurity & Hardening:** Risk Management Framework (RMF) alignment, least-privilege SSH/Deploy-key GitOps, endpoint patching, and isolated security validation.
