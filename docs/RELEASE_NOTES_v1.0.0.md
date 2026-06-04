# Frappe SEO Sitemap v1.0.0

Initial stable public release.

## What it is

Frappe SEO Sitemap is a dynamic SEO sitemap app for Frappe and Frappe Builder websites.

It helps generate a cleaner `/sitemap.xml` by allowing site owners to exclude technical routes, map non-canonical routes to canonical public URLs, add extra routes and define preferred route order.

## Main features

* Dynamic `/sitemap.xml`.
* Frappe Web Page support.
* Optional Frappe Builder Page support.
* Builder technical route cleanup.
* Canonical route aliases.
* Route exclusion patterns.
* Preferred route ordering.
* Manually added extra routes.
* Public canonical site URL configuration.
* No core Frappe modifications.

## Requirements

* Frappe Framework v16.
* A working Frappe bench and site.
* Access to `bench --site ... set-config`.
* Optional Frappe Builder support.
* Optional ERPNext compatibility when running on Frappe Framework v16.

## Compatibility

Tested with Frappe Framework v16.18.x and Frappe Builder v1.24.x.

ERPNext is not required. The app is expected to work on ERPNext v16 sites because it works at the Frappe website/sitemap layer and does not depend on ERPNext-specific modules.

## Author

Developed and maintained by [Yablonsky.io](https://yablonsky.io/).

AI tools and automation platform: [ai.yablonsky.io](https://ai.yablonsky.io/)

## Notes

No external API or third-party service is required.
