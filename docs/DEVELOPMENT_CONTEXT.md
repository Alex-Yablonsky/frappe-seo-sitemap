# Frappe SEO Sitemap — Development Context

This document explains the purpose, architecture and development rules for the `frappe_seo_sitemap` app.

It is intended for future maintainers, AI-assisted development sessions and version upgrades.

## Product purpose

Frappe SEO Sitemap is a small Frappe app that provides a dynamic, SEO-focused sitemap generator for Frappe and Frappe Builder websites.

The app solves the problem where default Frappe or Frappe Builder sitemap output may include technical, legacy or non-canonical routes such as:

* Builder technical page routes
* legacy file-based routes
* routes that already redirect elsewhere
* internal or utility routes that should not appear in the SEO sitemap

The app must keep sitemap generation dynamic. It must not become a static XML file that needs manual editing after every content update.

## Public positioning

Repository name:

```text
frappe-seo-sitemap
```

Frappe app name:

```text
frappe_seo_sitemap
```

Product title:

```text
Frappe SEO Sitemap
```

Publisher:

```text
Yablonsky.io
```

Base language:

```text
English
```

The public repository must be universal and must not include client-specific or project-specific data.

## Strict public-code rules

Do not hardcode:

* client domains
* client company names
* client route names
* private legal pages
* private Cloudflare or WAF settings
* emails that belong to a specific client project
* passwords, tokens, API keys or server paths

Site-specific configuration must stay in the Frappe `site_config.json` through `bench set-config`.

## Current architecture

The app provides a replacement `/sitemap.xml` page through:

```text
frappe_seo_sitemap/www/sitemap.py
frappe_seo_sitemap/www/sitemap.xml
```

The sitemap engine lives in:

```text
frappe_seo_sitemap/seo_sitemap.py
```

The engine collects routes from:

* Frappe default sitemap source when available
* published Web Page records
* published Builder Page records
* optional extra routes from site config

Then it applies:

* route aliases
* route exclusions
* duplicate removal
* preferred route ordering
* canonical site URL

## Configuration keys

The app reads the following settings from `frappe.conf` / `site_config.json`.

### `frappe_seo_sitemap_site_url`

Public base URL used to build `<loc>` values.

Example:

```json
"https://example.com"
```

### `frappe_seo_sitemap_exclude_routes`

JSON list of route patterns to exclude.

Example:

```json
["contact", "about", "pages/*"]
```

### `frappe_seo_sitemap_route_aliases`

JSON object mapping source routes to canonical routes.

Example:

```json
{
  "pages/page-xxxxx": "/"
}
```

### `frappe_seo_sitemap_route_order`

JSON list defining preferred ordering.

Example:

```json
["/", "services", "contact"]
```

### `frappe_seo_sitemap_extra_routes`

JSON list of additional routes to include.

Example:

```json
["custom-page", "legal/privacy"]
```

## Important behavior

The app must not use a static sitemap file.

The app must support dynamic content updates as long as the content is represented as published Frappe Web Page or Builder Page records.

The app must not modify Frappe core.

The app should remain upgrade-safe.

The app should avoid database schema changes unless a future version introduces a proper UI DocType for configuration.

## Testing checklist

After changes:

```bash
python3 -m py_compile frappe_seo_sitemap/seo_sitemap.py
python3 -m py_compile frappe_seo_sitemap/www/sitemap.py
```

Then on a target site:

```bash
bench --site your-site.example clear-cache
bench --site your-site.example clear-website-cache
```

Restart web process if Python code changed:

```bash
sudo supervisorctl restart your-bench-name-web:
```

Check sitemap:

```bash
curl -sL https://your-site.example/sitemap.xml
```

Check unwanted routes:

```bash
curl -sL https://your-site.example/sitemap.xml | grep -E "pages/page|contact|about"
```

## Versioning direction

Initial version:

```text
0.0.1
```

Recommended next public release:

```text
0.1.0
```

Suggested future improvements:

* optional UI DocType for sitemap settings
* support for priority and changefreq if needed
* sitemap index support for large sites
* better multilingual/hreflang support
* tests for route normalization and alias handling
* GitHub Actions test workflow

## Development principle

Keep the app generic.

Keep site-specific SEO rules in site configuration.

Keep the public code clean enough to be reused by any Frappe or Frappe Builder website.
