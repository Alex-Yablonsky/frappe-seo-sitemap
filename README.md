# Frappe SEO Sitemap

Dynamic SEO sitemap app for Frappe and Frappe Builder websites.

Frappe SEO Sitemap helps generate a cleaner `/sitemap.xml` for Frappe-based websites, especially when using Frappe Builder and technical routes such as `/pages/page-xxxxx`.

It keeps the sitemap dynamic, but allows site owners to clean up routes, define canonical aliases, exclude technical pages, and control the order of important URLs.

## Why this app exists

Some Frappe and Frappe Builder websites may expose technical or legacy routes in the default sitemap, for example:

* `/pages/page-xxxxx`
* `/contact`
* `/about`
* internal or utility routes that should not be part of the public SEO sitemap

Redirects and canonical URLs can help users and search engines understand the preferred URL, but they do not always remove unwanted routes from the generated sitemap.

This app provides a dynamic sitemap layer that can:

* keep sitemap generation automatic
* preserve published Web Page and Builder Page discovery
* replace technical routes with canonical aliases
* exclude unwanted routes by pattern
* keep the homepage as `/`
* add extra routes when needed
* define a preferred route order

## Features

* Dynamic `/sitemap.xml`
* Frappe Web Page support
* Frappe Builder Page support
* Builder canonical URL alias support
* Configurable route aliases
* Configurable route exclusions
* Configurable route order
* Optional extra routes
* No core Frappe modifications
* Site-specific settings stored outside the public app code

## Installation

From your Frappe bench:

```bash
bench get-app https://github.com/Alex-Yablonsky/frappe-seo-sitemap.git
bench --site your-site.example install-app frappe_seo_sitemap
bench --site your-site.example clear-cache
bench --site your-site.example clear-website-cache
```

Restart your web process if needed:

```bash
sudo supervisorctl restart your-bench-name-web:
```

## Configuration

All site-specific configuration should be stored in the site config, not in the app code.

### Set public site URL

```bash
bench --site your-site.example set-config frappe_seo_sitemap_site_url "https://your-site.example"
```

### Exclude routes

Use this to remove unwanted technical or legacy routes from the sitemap.

```bash
bench --site your-site.example set-config frappe_seo_sitemap_exclude_routes '["contact","about","pages/*"]'
```

### Route aliases

Use aliases to replace a technical route with a canonical route.

Example: replace a Builder technical homepage route with `/`.

```bash
bench --site your-site.example set-config frappe_seo_sitemap_route_aliases '{"pages/page-xxxxx":"/"}'
```

### Route order

Use this to place important routes first.

```bash
bench --site your-site.example set-config frappe_seo_sitemap_route_order '["/","about","contact"]'
```

### Extra routes

Use this if you want to manually add routes that are not discovered from Web Page or Builder Page records.

```bash
bench --site your-site.example set-config frappe_seo_sitemap_extra_routes '["custom-page","legal/privacy"]'
```

## Verification

Check the generated sitemap:

```bash
curl -sL https://your-site.example/sitemap.xml
```

Check for unwanted routes:

```bash
curl -sL https://your-site.example/sitemap.xml | grep -E "pages/page|contact|about"
```

If the command returns nothing, the unwanted routes are not present.

## Recommended workflow

1. Install the app.
2. Set the public site URL.
3. Add route aliases for technical Builder routes.
4. Add exclusion patterns for legacy or internal routes.
5. Clear Frappe website cache.
6. Check `/sitemap.xml`.
7. Submit the updated sitemap in Google Search Console.

## Configuration reference

| Setting                             |        Type | Purpose                                  |
| ----------------------------------- | ----------: | ---------------------------------------- |
| `frappe_seo_sitemap_site_url`       |      string | Public canonical domain for sitemap URLs |
| `frappe_seo_sitemap_exclude_routes` |   JSON list | Routes or wildcard patterns to exclude   |
| `frappe_seo_sitemap_route_aliases`  | JSON object | Source route to canonical route mapping  |
| `frappe_seo_sitemap_route_order`    |   JSON list | Preferred order for important routes     |
| `frappe_seo_sitemap_extra_routes`   |   JSON list | Additional routes to include             |

## Example

```bash
bench --site your-site.example set-config frappe_seo_sitemap_site_url "https://your-site.example"

bench --site your-site.example set-config frappe_seo_sitemap_exclude_routes '["contact","about","pages/*"]'

bench --site your-site.example set-config frappe_seo_sitemap_route_aliases '{"pages/page-xxxxx":"/"}'

bench --site your-site.example set-config frappe_seo_sitemap_route_order '["/","services","contact"]'

bench --site your-site.example clear-cache
bench --site your-site.example clear-website-cache
```

## Notes

This app does not replace proper canonical tags, redirects, or content structure. It helps keep the sitemap clean and aligned with the preferred SEO routes.

For best results, combine it with:

* correct canonical URLs
* 301 redirects for legacy routes
* clean public page routes
* meaningful internal linking
* Google Search Console sitemap submission

## License

MIT

## Developed by

Developed by [Yablonsky.io](https://yablonsky.io/) — human-led, AI-supported growth systems.

AI tools and automation platform: [ai.yablonsky.io](https://ai.yablonsky.io/)
