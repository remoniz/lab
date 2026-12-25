# Maintenance Log & Security Incident Report

Operational maintenance log, security incident documentation, and planned hardening steps for the self-hosted **Proxmox VE** homelab and pre-launch **WordPress / WooCommerce** storefront.

> **OPSEC Notice:** All internal IP addresses, server hostnames, database credentials, and local usernames are scrubbed prior to publication. Only the offending external IP address and related threat-actor Indicators of Compromise (IOCs) are retained for defensive reference.

---

## Security Incident Report — December 20, 2026

* **Status:** Contained, eradicated, and hardened (webstore intentionally kept offline pending Cloudflare Tunnel cutover).
* **Business Impact:** **Non-consequential / No customer PII exposure.** The storefront is pre-launch with zero real customer records, orders, or payment data.
* **Root Cause:** Publicly exposed `/phpmyadmin/` endpoint on port `443` allowed an external actor to authenticate directly into the MariaDB database and execute SQL queries.
* **Host Integrity:** WordPress core checksums verified clean (`wp core verify-checksums --skip-plugins`). Root SSH keys (`/root/.ssh/authorized_keys`) on both the webstore VM and AI VM remained untouched.

### Indicators of Compromise (IOCs)

| Field | Value |
| --- | --- |
| **Source IP** | `222.94.17.159` |
| **Geolocation / Network** | Nanjing, Jiangsu, China — Chinanet / Chinanet JS (`AS4134 CHINANET BACKBONE`) |
| **User-Agents** | `Mozilla/5.0 (ARTEX)`, `python-requests/2.32.5`, `curl/8.22.0` |
| **Database Artifacts** | Rogue admin account `artexsupport` (`ID 900001`), 3 additional unauthorized admin accounts (`wp_support_9x`, `wpsupport_x2`, `wpapp_x9417`), and malicious `wp_snippets` dropper (`id = 5`, `arc9445 probe`) |
| **Disk Artifacts** | `arx-probe/arx-probe.php`, `arx-shell.php`, `arc9445_x.php` |
| **Redis Artifact** | Test key `arxkey` |

### Timeline (Dec 20, 2026 — UTC)

1. **`12:18:04`** — `222.94.17.159` accessed `/phpmyadmin/index.php` and authenticated (`POST` → `302`).
2. **`12:18:43`** — Inserted rogue administrator account (`artexsupport`) and malicious PHP Code Snippet (`arc9445 probe`, `wp_snippets` `id = 5`) via SQL in phpMyAdmin.
3. **`12:32:49`** — Code snippet dropped webshell scripts (`arx-probe.php`, `arx-shell.php`) to disk.
4. **`12:34:19`** — Post-exploitation reconnaissance read `wp-config.php` database configuration values.

### Remediation Completed (December 24, 2026)

* Quarantined all malicious webshell files outside the web root (`/root/quarantine/`).
* Deleted malicious snippet (`wp_snippets` `id = 5`) and removed all 4 unauthorized administrator accounts.
* Shuffled WordPress security salts in `wp-config.php` and locked permissions (`640 root:www-data`).
* Rotated MariaDB application password and primary WordPress administrator password.
* Verified WordPress core integrity (`wp core verify-checksums --skip-plugins`) — clean.
* Disabled public `/phpmyadmin/` access in Apache (`a2disconf phpmyadmin`).
* Hardened local Redis (`/etc/redis/redis.conf`) by disabling `CONFIG`, `FLUSHALL`, `FLUSHDB`, and `SHUTDOWN` via `rename-command` and removed test key `arxkey`.
* Updated both the webstore VM and AI VM onto Ubuntu kernel `7.0.0-56-generic`.
* Verified AI VM listening ports (`ss -tulpn`) and SSH keys — clean, no compromise detected.

---

## Planned Ingress, Security & Shipping Policy

* **Cloudflare Tunnel Cutover:** Deploy `cloudflared`, migrate DNS from No-IP to Cloudflare, and close inbound ports `80`/`443` on the edge router before starting Apache.
* **Cloudflare WAF Geo-Challenge:** Add a free Cloudflare WAF custom rule to issue a Managed Challenge (or block) for traffic originating **outside North America (United States, Canada, and Mexico)** to cut off overseas automated scanners such as `AS4134`.
* **Shipping Scope Policy (Pre-Launch):** Restrict storefront shipping strictly to the **United States** (with **Canada and Mexico** optional once accurate live postage rates are configured in WooCommerce). No overseas/ocean-freight shipping is offered in order to protect collectible comic books from water and transit damage.

---

## Maintenance Backlog

- [x] Complete Cloudflare Tunnel cutover and close inbound ports `80`/`443`
  - *Completed: Dec 24, 2026 — 8:37 PM EST*
- [ ] Configure Cloudflare WAF geo-challenge rule for traffic outside US, Canada, and Mexico *(Optional — `Protect WP Login` currently applies Managed Challenge to all IPs)*
  - *Reviewed: Dec 24, 2026 — 8:37 PM EST*
- [ ] Fix missing MariaDB primary keys on `wp_termmeta`, `wp_term_relationships`, and `wp_options`
- [ ] Install *WP All Import - Product Import for WooCommerce* companion plugin and run the 938-comic CLZ CSV import
- [x] Install ClamAV on both the webstore VM and AI VM and schedule weekly scans as defense-in-depth
  - [x] **AI VM**: Installed ClamAV 1.5.5, configured Sunday 3:00 AM cron job, baseline scan clean
    - *Completed: Dec 24, 2026 — 1:18 PM EST* (`1,043 files scanned, 0 infected, 27s`)
  - [x] **Webstore VM**: Installed ClamAV 1.5.5, configured Sunday 3:00 AM cron job, baseline scan clean
    - *Completed: Dec 24, 2026 — 7:54 PM UTC* (`286,432 files scanned, 0 infected, 91m 2s`)
- [x] Update root `README.md` and commit sanitized docs to GitHub
  - *Completed: Dec 24, 2026 — 8:37 PM EST*
- [ ] Install Ansible on the AI VM and configure a weekly cron-scheduled playbook for automated Linux updates

## Weekly ClamAV Scan Log

| Date | AI VM | Webstore VM | Status |
| :--- | :--- | :--- | :--- |
| 2026-12-24 (Baseline) | 1,043 files, 0 infected (27s) | 286,432 files, 0 infected (91m 2s) | Clean |

### 2026-12-24 — Cloudflare Tunnel Migration, WAF Hardening & KeePass Pairing
- Migrated `candmmerchandise.com` and `www.candmmerchandise.com` to a Cloudflare Tunnel (`<TUNNEL_ID>.cfargotunnel.com`).
- Deleted legacy `A` records exposing the origin IP; retained `MX` and `TXT` records.
- Closed inbound TCP ports `80` and `443` on the eero router.
- Commented out port `80` HTTPS rewrite rules in `/etc/apache2/sites-available/wordpress.conf` to resolve `ERR_TOO_MANY_REDIRECTS` and restore `200 OK` responses on `http://localhost:80`.
- Deployed Cloudflare Managed Challenge custom rule (`Protect WP Login`) for `/wp-login.php` across all IPs (fixed doubled expression typo) and enabled Bot Fight Mode.
- Verified KeePass 2.62 x64 integration in Chrome via `KeePassRPC.plgx` and the Kee extension; fixed URL matching and stray apostrophe in username.
- Installed WooCommerce Shipping; WooCommerce background database update in progress.
- Deactivated plugins under review: `Media Sync Pro` (candidate for removal) and `Product Visibility by User Role for WooCommerce`.
