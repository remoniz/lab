# Runbook: C&M Merchandise — CLZ & WooCommerce Plot and Pricing Enrichment Workflow

![CLZ & WooCommerce Enrichment Workflow Diagram](./clz-woocommerce-enrichment-diagram.png)

## 1. Purpose & Architecture
This n8n workflow runs on a self-hosted Ubuntu AI VM (`candai001`) to inspect WooCommerce comic book products (`candmmerchandise.com`) missing plot descriptions, query public MediaWiki JSON APIs for issue-level metadata, generate spoiler-free synopses with `<b>` tags for CLZ compatibility via local Ollama (`llama3.1:latest`), and output a downloadable HTML review sheet (`missing_descriptions_review.html`).

### Workflow Node Pipeline
| Node Name | Node Type | Role |
| :--- | :--- | :--- |
| **Manual Trigger** | Trigger | Initiates batch execution on demand |
| **Get many products** | WooCommerce | Pulls product batches and `meta_data` from `candmmerchandise.com` |
| **Filter** | Filter | Isolates products with empty descriptions |
| **Wiki Search** | HTTP Request | Searches MediaWiki JSON API (`marvel.fandom.com`, `dc.fandom.com`, `en.wikipedia.org`) for matching issue page IDs |
| **Wiki Fetch** | HTTP Request | Retrieves raw wikitext for the matched page ID |
| **Wiki Parser** | Code (JavaScript) | Strips wikitext markup and extracts `StoryTitle1`, `StoryArc1`, `Synopsis1`, `Solicit`, `Notes`, and `cover_price` |
| **Ollama Synopsis** | AI / LLM (`llama3.1:latest`) | Generates spoiler-free, hype-free plot summaries using `<b>` tags for interior story titles |
| **Map Descriptions** | Code (JavaScript) | Parses Ollama JSON output and pairs descriptions with product records |
| **HTML Review Sheet** | Code (JavaScript) | Compiles price signals, applies margin-safe floor pricing, and renders `missing_descriptions_review.html` |

---

## 2. Pricing & UI Rules Implemented
* **Price Signals Displayed:**
  * **Woo Price:** Current WooCommerce `regular_price` / `price` (`EMPTY` flagged in red; existing prices in green)
  * **Your Cost:** Parsed from WooCommerce custom field `_price_purchased`
  * **CLZ Value:** Parsed from custom market value metadata (`EMPTY` flagged in red when unpopulated)
  * **Original Price:** Parsed from WooCommerce cover price metadata or Fandom `OriginalPrice` / `CoverPrice` / `Price` wikitext
* **Margin-Safe Suggested Price Logic (when Woo Price is empty):**
  * Evaluates the highest value among: **CLZ Value**, **1.5x Your Cost** (`Math.ceil(yourCost * 1.5)`), **Original Price**, and a mandatory **$4.00 minimum floor**.
* **Review Sheet Features:**
  * Live HTML bold preview (`<b>`) synced with an editable raw HTML `<textarea>`
  * One-click **Copy HTML for CLZ** button
  * Direct **Check eBay Sold Comps** search link pre-filtered to completed/sold comic listings (`_sacat=259104&LH_Sold=1&LH_Complete=1`)

---

## 3. Troubleshooting Log & Resolved Issues

| Issue Encountered | Root Cause | Resolution |
| :--- | :--- | :--- |
| **Original Cover Price showing `-`** | `Wiki Parser` was not extracting or exporting `cover_price` from Fandom wikitext fields, and `HTML Review Sheet` wasn't checking cover price metadata. | Updated `Wiki Parser` to extract `OriginalPrice`, `CoverPrice`, and `Price` into `cover_price`, and updated `HTML Review Sheet` to fall back between WooCommerce cover metadata and `wiki.cover_price`. |
| **Node name mismatch breaking cross-node references** | Generic node names (`HTTP Request`, `Code in JavaScript`) made node references fragile when renaming `Wiki Parser`. | Standardized node names across the canvas and aligned `$('Wiki Parser').all()` in `HTML Review Sheet`. |
| **`SyntaxError: Invalid or unexpected token` in `HTML Review Sheet`** | Literal `</script>` inside the JavaScript template string triggered a parser error in n8n's `JsTaskRunnerSandbox`. | Escaped the closing tag as `<\/script>` inside the template literal. |
| **Purchase price (`Your Cost`) showing `-` despite being imported** | Three compounding causes: (1) n8n's Table view truncated columns past the 40-column limit, hiding `meta_data`; (2) WPCode PHP snippet (`is_protected_meta`) wasn't needed because underscore keys were already exposed; (3) the actual WP All Import custom field key in `meta_data` was `_price_purchased` (with a trailing `d`), not `_price_purchase`. | Switched n8n output panel to **JSON** view to inspect `meta_data`, removed the unnecessary WPCode snippet, and updated the `HTML Review Sheet` regex to `/^_?price_purchased$/i` with currency symbol stripping (`parseCurrency`). |

---

## 4. Current Status & Next Session Checkpoint
* **Status (November 29, 2026):** Completed and verified for the day. The workflow successfully generates `missing_descriptions_review.html` with accurate WooCommerce prices, `_price_purchased` cost values, original cover prices, `$4.00` minimum floor calculations, live `<b>` previews, and working clipboard copy buttons.
* **Pending Future Tasks:**
  1. Add a WooCommerce batch-update branch to write approved descriptions and prices back to `candmmerchandise.com`.
  2. Export CLZ `Value` data into WooCommerce metadata so **CLZ Value** populates automatically.
  3. Resolve cover image matching for the remaining 2,075 draft products imported without images.
