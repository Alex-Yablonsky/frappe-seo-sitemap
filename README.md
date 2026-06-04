# Frappe SEO Sitemap

Dynamic SEO sitemap app for Frappe and Frappe Builder websites.

Current release: **v1.0.0**

Developed and maintained by [Yablonsky.io](https://yablonsky.io/).

Frappe SEO Sitemap helps generate a cleaner `/sitemap.xml` for Frappe-based websites, especially when using Frappe Builder and technical routes such as `/pages/page-xxxxx`.

It keeps sitemap generation dynamic while giving site owners control over canonical routes, exclusions, extra URLs and route ordering.

---

## Why this app exists

Some Frappe and Frappe Builder websites may expose technical, legacy or non-canonical routes in the default sitemap, for example:

* `/pages/page-xxxxx`
* `/contact`
* `/about`
* old file-based pages
* internal or utility routes
* routes that already redirect elsewhere

Redirects and canonical URLs can help users and search engines understand the preferred URL, but they do not always remove unwanted URLs from the generated sitemap.

This app provides a dynamic sitemap layer that can:

* keep sitemap generation automatic;
* preserve published Web Page and Builder Page discovery;
* replace technical routes with canonical aliases;
* exclude unwanted routes by pattern;
* keep the homepage as `/`;
* add extra routes when needed;
* define a preferred route order;
* avoid editing a static XML file after every content change.

---

## Main features

* Dynamic `/sitemap.xml`.
* Frappe Web Page support.
* Optional Frappe Builder Page support.
* Builder technical route cleanup.
* Canonical route aliases.
* Route exclusion patterns.
* Preferred route ordering.
* Manually added extra routes.
* Canonical site URL configuration.
* No core Frappe modifications.
* Site-specific settings stored outside the public app code.

---

## Requirements

* Frappe Framework v16.
* A working Frappe bench and site.
* Access to `bench --site ... set-config`.
* Web server / supervisor setup already configured by the Frappe bench.
* Optional: Frappe Builder, if the site uses Builder pages.
* Optional: ERPNext, if the same site also runs ERPNext.

No external API, SaaS account or third-party service is required.

---

## Compatibility

### Tested with

* Frappe Framework v16.18.x.
* Frappe Builder v1.24.x.
* Ubuntu-based production bench environment.

### ERPNext compatibility

ERPNext is **not required**.

The app is expected to work on ERPNext v16 sites that run on Frappe Framework v16, because it does not depend on ERPNext DocTypes or ERPNext-specific modules. It works at the Frappe website/sitemap layer.

### Frappe Builder compatibility

Frappe Builder is optional.

When Builder is installed, the app can help clean technical Builder routes and replace them with canonical public routes.

---

## Installation

From your Frappe bench:

```
bench get-app https://github.com/Alex-Yablonsky/frappe-seo-sitemap.git
bench --site your-site.example install-app frappe_seo_sitemap
bench --site your-site.example clear-cache
bench --site your-site.example clear-website-cache
```

Restart your web process if needed:

```
sudo supervisorctl restart your-bench-name-web:
```

---

## Configuration

All site-specific configuration should be stored in the site config, not in the app code.

### Set public site URL

Use the canonical public domain of the website:

```
bench --site your-site.example set-config frappe_seo_sitemap_site_url "https://your-site.example"
```

### Exclude routes

Use this to remove unwanted technical or legacy routes from the sitemap:

```
bench --site your-site.example set-config frappe_seo_sitemap_exclude_routes '["contact","about","pages/*"]'
```

### Route aliases

Use aliases to replace a technical route with a canonical route.

Example: replace a Builder technical homepage route with `/`:

```
bench --site your-site.example set-config frappe_seo_sitemap_route_aliases '{"pages/page-xxxxx":"/"}'
```

### Route order

Use this to place important routes first:

```
bench --site your-site.example set-config frappe_seo_sitemap_route_order '["/","services","contact"]'
```

### Extra routes

Use this if you want to manually add routes that are not discovered from Web Page or Builder Page records:

```
bench --site your-site.example set-config frappe_seo_sitemap_extra_routes '["custom-page","legal/privacy"]'
```

---

## Configuration keys

| Key                                 | Type        | Purpose                                  |
| ----------------------------------- | ----------- | ---------------------------------------- |
| `frappe_seo_sitemap_site_url`       | string      | Public canonical domain for sitemap URLs |
| `frappe_seo_sitemap_exclude_routes` | JSON list   | Routes or wildcard patterns to exclude   |
| `frappe_seo_sitemap_route_aliases`  | JSON object | Source route to canonical route mapping  |
| `frappe_seo_sitemap_route_order`    | JSON list   | Preferred order for important routes     |
| `frappe_seo_sitemap_extra_routes`   | JSON list   | Additional routes to include             |

---

## Example configuration

```
bench --site your-site.example set-config frappe_seo_sitemap_site_url "https://your-site.example"

bench --site your-site.example set-config frappe_seo_sitemap_exclude_routes '["contact","about","pages/*"]'

bench --site your-site.example set-config frappe_seo_sitemap_route_aliases '{"pages/page-xxxxx":"/"}'

bench --site your-site.example set-config frappe_seo_sitemap_route_order '["/","services","contact"]'

bench --site your-site.example set-config frappe_seo_sitemap_extra_routes '["legal/privacy","legal/cookies"]'
```

---

## Verification

Check the generated sitemap:

```
curl -sL https://your-site.example/sitemap.xml
```

Check for unwanted routes:

```
curl -sL https://your-site.example/sitemap.xml | grep -E "pages/page|contact|about"
```

If the command returns nothing, the unwanted routes are not present.

---

## Recommended SEO workflow

1. Create or publish the required Web Pages / Builder Pages.
2. Define clean public routes.
3. Add route aliases for technical Builder routes.
4. Add exclusion patterns for legacy or internal routes.
5. Set the public site URL.
6. Check `/sitemap.xml`.
7. Submit the updated sitemap in Google Search Console.
8. Keep redirects, canonical tags and internal links aligned with the sitemap.

---

## What this app does not replace

This app does not replace proper SEO architecture. It helps keep the sitemap clean and aligned with the preferred public routes.

You should still maintain:

* correct canonical URLs;
* 301 redirects for legacy routes;
* clean public page routes;
* useful internal linking;
* proper robots.txt rules;
* Google Search Console sitemap submission.

---

## Development notes

Compile-check the Python files:

```
python3 -m py_compile frappe_seo_sitemap/seo_sitemap.py
python3 -m py_compile frappe_seo_sitemap/www/sitemap.py
```

Typical release flow:

```
git status
git add README.md docs/RELEASE_NOTES_v1.0.0.md frappe_seo_sitemap/__init__.py
git commit -m "Release v1.0.0: document compatibility and requirements"
git tag -a v1.0.0 -m "Frappe SEO Sitemap v1.0.0"
git push origin main
git push origin v1.0.0
```

---

## Author

Developed and maintained by [Yablonsky.io](https://yablonsky.io/).

For business, automation, AI, SEO and Frappe-related projects, visit [Yablonsky.io](https://yablonsky.io/).

AI tools and automation platform: [ai.yablonsky.io](https://ai.yablonsky.io/)

---

## License

MIT
