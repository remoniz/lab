# AI Inference & Automation Stack Upgrade (`<ai-vm>`)

* **Date:** 2026-11-28
* **Target Node:** `<ai-vm>` (Proxmox VE Guest)
* **Change Category:** Application Stack Upgrade, Pre-Migration Volume Backups & Image Hygiene

## 1. Pre-Upgrade Data Volume Backups
Before pulling updated container images or applying schema migrations, created full compressed archives in `~/backups/` for both persistent application data stores:
* **Open WebUI Named Volume (`open-webui` -> `/app/backend/data`):** Archived via ephemeral `alpine` container (`--volumes-from open-webui`) to `open-webui-2026-11-29.tar.gz` (`964 MB`).
* **n8n Host Bind Mount (`~/.n8n` -> `/home/node/.n8n`):** Archived locally to `n8n-2026-11-29.tar.gz` (`675 KB`).

## 2. Native Inference Engine & Model Refresh
1. **Ollama Engine Upgrade:** Executed the official installer (`curl -fsSL https://ollama.com/install.sh | sh`) to upgrade the native `ollama` binary to **`v0.40.19`** while preserving existing local model storage and restarting `ollama.service`.
2. **Model Weight Verification:** Ran `ollama pull llama3.1:latest` to verify SHA-256 digests and refresh local model layers (`4.9 GB`).

## 3. Containerized Application Upgrades
1. **Open WebUI (`TCP/3000`):**
   * Pulled latest image (`ghcr.io/open-webui/open-webui:main`, digest `sha256:ff7f7cbb...`).
   * Stopped and removed the previous container and recreated `open-webui` with `--restart always`, `--add-host=host.docker.internal:host-gateway`, and persistent volume mount `open-webui:/app/backend/data`.
2. **n8n Workflow Automation (`TCP/5678`):**
   * Pulled latest image (`n8nio/n8n:latest`).
   * Recreated `n8n` with `--restart unless-stopped`, preserved `N8N_SECURE_COOKIE=false` for internal LAN HTTP access, timezone settings (`America/New_York`), and persistent bind mount `~/.n8n:/home/node/.n8n`.
3. **Image Cleanup:** Purged superseded intermediate and dangling container image layers with `docker image prune -f`.

## 4. Verification
* Confirmed `ollama.service` (`v0.40.19`), `open-webui` (`Up`, port `3000`), and `n8n` (`Up`, port `5678`) are running cleanly with existing chat histories, credentials, and workflows intact.
* Synchronized multi-node telemetry and rebuilt the root repository index via `~/scripts/sync-all.sh`.
