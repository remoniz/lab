# Cloudflare Tunnel Setup & WAF Hardening (`candmmerchandise.com`)

**Date:** 2026-12-24

## Overview
- Routed public traffic through a Cloudflare Tunnel (`cloudflared`) to eliminate open inbound ports on the home router and hide the origin public IP.
- Disabled inbound TCP `80` and `443` port forwards on the eero router.
- Removed legacy `A` records exposing the origin IP and replaced root (`@`) and `www` with proxied `CNAME` records pointing to `<TUNNEL_ID>.cfargotunnel.com`.

## Origin Configuration
- Tunnel destination: `http://localhost:80`
- Cloudflare SSL/TLS encryption mode: `Full`
- Apache fix: Commented out Certbot's `RewriteEngine`, `RewriteCond`, and `RewriteRule` HTTPS redirect lines in `/etc/apache2/sites-available/wordpress.conf` to stop `ERR_TOO_MANY_REDIRECTS` loops on port `80`.
- Reloaded Apache: `sudo systemctl reload apache2`

## WAF & Bot Protection
- **Custom Rule (`Protect WP Login`):** Managed Challenge for all IPs matching `(http.request.uri.path contains "/wp-login.php")`
- **Bot Fight Mode:** Enabled
- Verified `robots.txt` contains standard WordPress/WooCommerce disallow rules.

## Credential Management
- Paired KeePass 2.62 x64 with Chrome via `KeePassRPC.plgx` and the Kee extension.
- Confirmed domain URL matching (`https://candmmerchandise.com`) and resolved username typo.
