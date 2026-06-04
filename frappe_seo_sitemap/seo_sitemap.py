from __future__ import annotations

import fnmatch
import json
from urllib.parse import urlparse

import frappe
from frappe.utils import get_url, today


DEFAULT_EXCLUDE_ROUTES = [
    "sitemap.xml",
    "robots.txt",
    "desk*",
    "app*",
    "api/*",
    "assets/*",
    "files/*",
    "private/*",
    "backups/*",
    "login",
    "logout",
    "me",
    "update-password",
    "reset-password",
    "printview*",
]


def _load_conf(name, default):
    value = getattr(frappe.conf, name, None)

    if value in (None, ""):
        return default

    if isinstance(value, str):
        try:
            return json.loads(value)
        except Exception:
            if isinstance(default, list):
                return [item.strip() for item in value.split(",") if item.strip()]
            return value

    return value


def normalize_route(value):
    if value is None:
        return ""

    route = str(value).strip()

    if route.startswith("http://") or route.startswith("https://"):
        route = urlparse(route).path or "/"

    route = route.split("?", 1)[0].split("#", 1)[0]
    route = route.strip("/")

    if route in ("", "index"):
        return ""

    return route


def route_to_path(route):
    route = normalize_route(route)
    return "/" if not route else "/" + route


def path_to_route(path):
    return normalize_route(path)


def get_site_base_url():
    custom_url = _load_conf("frappe_seo_sitemap_site_url", None)
    base_url = custom_url or get_url()
    return str(base_url).rstrip("/")


def route_to_loc(route):
    return get_site_base_url() + route_to_path(route)


def route_matches(route, pattern):
    route = normalize_route(route)
    pattern = normalize_route(pattern)

    if not pattern:
        return not route

    return fnmatch.fnmatch(route, pattern)


def is_excluded(route, patterns):
    route = normalize_route(route)

    for pattern in patterns:
        if route_matches(route, pattern):
            return True

    return False


def make_link(route, lastmod=None):
    route = normalize_route(route)

    return {
        "route": route,
        "loc": route_to_loc(route),
        "lastmod": lastmod or today(),
    }


def get_default_frappe_links():
    """Reuse Frappe's own dynamic sitemap source when available."""
    context = frappe._dict()

    try:
        from frappe.www import sitemap as frappe_sitemap

        result = frappe_sitemap.get_context(context)

        if isinstance(result, dict):
            context.update(result)

    except Exception:
        return []

    links = []

    for item in context.get("links") or []:
        if isinstance(item, str):
            links.append(make_link(item))
            continue

        loc = item.get("loc") if isinstance(item, dict) else getattr(item, "loc", None)
        lastmod = item.get("lastmod") if isinstance(item, dict) else getattr(item, "lastmod", None)

        if loc:
            links.append(make_link(loc, lastmod))

    return links


def get_web_page_links():
    """Collect published Web Page routes directly as a fallback/additional source."""
    if not frappe.db.exists("DocType", "Web Page"):
        return []

    meta = frappe.get_meta("Web Page")

    if not meta.has_field("route"):
        return []

    fields = ["name", "route"]

    if meta.has_field("modified"):
        fields.append("modified")

    filters = {}

    if meta.has_field("published"):
        filters["published"] = 1

    links = []

    for row in frappe.get_all("Web Page", fields=fields, filters=filters, limit_page_length=1000):
        route = normalize_route(row.get("route"))

        if route:
            links.append(make_link(route, row.get("modified")))

    return links


def get_builder_page_links():
    """Collect published Frappe Builder routes directly."""
    if not frappe.db.exists("DocType", "Builder Page"):
        return []

    meta = frappe.get_meta("Builder Page")

    if not meta.has_field("route"):
        return []

    fields = ["name", "route"]

    for optional_field in ["modified", "published", "disable_indexing", "canonical_url"]:
        if meta.has_field(optional_field):
            fields.append(optional_field)

    filters = {}

    if meta.has_field("published"):
        filters["published"] = 1

    links = []

    for row in frappe.get_all("Builder Page", fields=fields, filters=filters, limit_page_length=1000):
        if row.get("disable_indexing"):
            continue

        route = normalize_route(row.get("route"))

        if route:
            links.append(make_link(route, row.get("modified")))

    return links


def get_builder_canonical_aliases():
    """Map Builder technical routes to their canonical URLs when possible."""
    aliases = {}

    if not frappe.db.exists("DocType", "Builder Page"):
        return aliases

    meta = frappe.get_meta("Builder Page")

    if not meta.has_field("route") or not meta.has_field("canonical_url"):
        return aliases

    fields = ["name", "route", "canonical_url"]

    filters = {}

    if meta.has_field("published"):
        filters["published"] = 1

    for row in frappe.get_all("Builder Page", fields=fields, filters=filters, limit_page_length=1000):
        route = normalize_route(row.get("route"))
        canonical = row.get("canonical_url")

        if not route or not canonical:
            continue

        canonical_path = urlparse(canonical).path or "/"
        aliases[route] = path_to_route(canonical_path)

    return aliases


def get_configured_aliases():
    configured = _load_conf("frappe_seo_sitemap_route_aliases", {})

    if not isinstance(configured, dict):
        return {}

    return {
        normalize_route(source): normalize_route(target)
        for source, target in configured.items()
    }


def get_route_aliases():
    aliases = get_builder_canonical_aliases()
    aliases.update(get_configured_aliases())
    return aliases


def apply_alias(route, aliases):
    route = normalize_route(route)

    if route in aliases:
        return normalize_route(aliases[route])

    return route


def get_extra_routes():
    extra_routes = _load_conf("frappe_seo_sitemap_extra_routes", [])
    result = []

    if not isinstance(extra_routes, list):
        return result

    for item in extra_routes:
        if isinstance(item, str):
            result.append(make_link(item))
        elif isinstance(item, dict):
            route = normalize_route(item.get("route") or item.get("path") or item.get("loc"))

            if route or item.get("route") in ("", "/"):
                result.append(make_link(route, item.get("lastmod")))

    return result


def get_route_order():
    configured = _load_conf("frappe_seo_sitemap_route_order", ["/"])

    if not isinstance(configured, list):
        configured = ["/"]

    return [normalize_route(item) for item in configured]


def sort_links(links):
    order = get_route_order()
    order_index = {route: index for index, route in enumerate(order)}

    def key(item):
        route = normalize_route(item.route)
        return (
            order_index.get(route, 9999),
            0 if route == "" else 1,
            route,
        )

    return sorted(links, key=key)


def get_raw_links():
    links = []
    links.extend(get_default_frappe_links())
    links.extend(get_web_page_links())
    links.extend(get_builder_page_links())
    links.extend(get_extra_routes())
    return links


def get_sitemap_links():
    exclude_routes = DEFAULT_EXCLUDE_ROUTES + _load_conf(
        "frappe_seo_sitemap_exclude_routes",
        [],
    )

    aliases = get_route_aliases()
    seen = {}
    links = []

    for item in get_raw_links():
        original_route = normalize_route(item.get("route"))
        final_route = apply_alias(original_route, aliases)

        if is_excluded(final_route, exclude_routes):
            continue

        if final_route == original_route and is_excluded(original_route, exclude_routes):
            continue

        loc = route_to_loc(final_route)

        if loc not in seen:
            seen[loc] = True
            links.append(
                frappe._dict(
                    {
                        "route": final_route,
                        "loc": loc,
                        "lastmod": item.get("lastmod") or today(),
                    }
                )
            )

    return sort_links(links)


def get_context(context):
    context.no_cache = 1
    context.links = get_sitemap_links()
    return context