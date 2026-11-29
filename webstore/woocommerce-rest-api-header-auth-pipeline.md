# Runbook: WooCommerce REST API Header Auth & n8n + Ollama Staging Pipeline

## 1. Environment & Topology
| Node | Role | Stack |
| :--- | :--- | :--- |
| `<WEBSTORE_VM>` | WooCommerce Storefront (`<DOMAIN>`) | Ubuntu Pro 26.04.1 LTS, Apache 2.4, PHP-FPM, MariaDB |
| `<AI_VM>` | Local AI & Automation Node | Ubuntu Pro 26.04.1 LTS, n8n (`:5678`), Ollama (`llama3.1:latest`) |

---

## 2. Apache Basic Authentication Fix (`<WEBSTORE_VM>`)

### Root Cause
By default, Apache strips the HTTP `Authorization` header before passing requests to PHP-FPM/FastCGI. Calling `/wp-json/wc/v3/products` with `Authorization: Basic` (and n8n's `Include Credentials in Query` disabled) fails with `401 Unauthorized` unless both `.htaccess` and the active SSL VirtualHost pass the header through.

### Step 1: Persistent SSH Session (`tmux`)
Always execute configuration changes inside a named `tmux` session on `<WEBSTORE_VM>` to prevent orphaned `nano` swap locks on disconnect:
```bash
ssh -t <USER>@<WEBSTORE_IP> "tmux new -A -s webstore"
```
*(If an orphaned `.htaccess.swp` lock exists from an earlier disconnect, clear it first: `sudo pkill -f "nano.*htaccess" ; sudo rm -f /var/www/html/.htaccess.swp`)*

### Step 2: Configure `.htaccess` (Outside WordPress Managed Block)
Place `SetEnvIf` **above** `# BEGIN WordPress` in `/var/www/html/.htaccess` so permalink saves or WordPress updates do not overwrite it:
```apache
SetEnvIf Authorization "(.*)" HTTP_AUTHORIZATION=$1

# BEGIN WordPress
<IfModule mod_rewrite.c>
RewriteEngine On
RewriteRule .* - [E=HTTP_AUTHORIZATION:%{HTTP:Authorization}]
RewriteBase /
RewriteRule ^index\.php$ - [L]
RewriteCond %{REQUEST_FILENAME} !-f
RewriteCond %{REQUEST_FILENAME} !-d
RewriteRule . /index.php [L]
</IfModule>
# END WordPress
```

### Step 3: Enable `CGIPassAuth On` in Active SSL VirtualHost
1. Identify the active `:443` VirtualHost config:
   ```bash
   sudo apache2ctl -S
   ```
2. Edit `/etc/apache2/sites-enabled/wordpress-le-ssl.conf` and add `CGIPassAuth On` inside `<Directory /var/www/html>`:
   ```apache
   <Directory /var/www/html>
       Options +FollowSymlinks
       AllowOverride All
       CGIPassAuth On
       Require all granted
   </Directory>
   ```
3. Validate syntax and reload Apache:
   ```bash
   sudo apache2ctl configtest && sudo systemctl reload apache2
   ```
   *Expected output:* `Syntax OK`

---

## 3. Header Auth Verification (`<AI_VM>`)

Run a direct `curl` test from `<AI_VM>` using HTTP Basic Auth (no query-string keys):
```bash
curl -i -s -u "<CONSUMER_KEY>:<CONSUMER_SECRET>" \
  "https://<DOMAIN>/wp-json/wc/v3/products?per_page=1" | head -n 25
```
* **Expected Status:** `HTTP/1.1 200 OK`
* **Expected Headers:** `Access-Control-Allow-Headers: Authorization, ...` and `X-WP-Total` reflecting catalog count.
* **n8n Credential Behavior:** When configuring the **WooCommerce account** credential in n8n (`http://<AI_VM_IP>:5678`), set **WooCommerce URL** to `https://<DOMAIN>` (no trailing slash) and toggle **Include Credentials in Query** to **OFF**. If n8n's built-in credential test button flags a false warning against `/system_status`, close the modal and execute the **Get many products** node directly—it targets `/wp-json/wc/v3/products` and succeeds over header auth.

---

## 4. Safe Human-Approved Batch Workflow (`n8n` + `Ollama`)

### Pipeline Architecture
```text
[Manual Trigger]
      │
      ▼
[WooCommerce: Get many products]  ──► Return All: OFF | Limit: 5 (batch test)
      │
      ▼
[Ollama: Message a model]         ──► Model: llama3.1:latest (extract/enrich target fields)
      │
      ▼
[Convert to File / Write CSV]     ──► Stage to disk for manual Y/N review (NO direct live writes)
```

### Key Safeguards
1. **Batch Throttling:** Keep **Return All** toggled **OFF** and set **Limit** to `5`–`10` during testing so `llama3.1:latest` does not queue the entire catalog sequentially.
2. **Scoped Prompt Payload:** Map only required fields (`id`, `sku`, `name`, `description`, and targeted `meta_data` keys such as `_notes`, `_writer`, `_artist`) into **Message a model** rather than passing the full raw WooCommerce JSON object.
3. **Human-in-the-Loop Gate:** Never wire **Message a model** directly into a WooCommerce **Update a product** node on live inventory. Stage proposed edits to a review file (`id`, `sku`, `name`, `current_value`, `proposed_value`, `approved`), verify accuracy, and run a separate approval workflow filtered strictly to `approved == "Y"`.

---

## 5. Operational Security (OPSEC) Notes
* **No Secrets or Internal Topology in Repo:** Private LAN IP addresses, hostnames, usernames, and API keys are omitted from public documentation.
* **No Secrets in URLs:** `Include Credentials in Query` remains **OFF** so Consumer Key/Secret pairs never appear in Apache access logs or proxy histories.
* **Key Hygiene:** Store WooCommerce Read/Write keys in KeePass; never commit `.env`, `curl` test strings, or n8n credential exports to the public repository.
