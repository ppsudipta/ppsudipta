"""Synchronize public Credly badges. No credentials, dependencies, or third-party action."""
import html
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

PROFILE = "https://www.credly.com/users/ppsudipta"
ENDPOINT = PROFILE + "/badges.json"
ROOT = Path(__file__).resolve().parents[1]
JSON_PATH = ROOT / "credly" / "badges.json"
README = ROOT / "README.md"
START = "<!-- CREDLY:START -->"
END = "<!-- CREDLY:END -->"
UUID = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")
MAX_PAGES = 50


def text(value, field, required=True):
    if not isinstance(value, str) or not value.strip() or len(value) > 300:
        if required:
            raise ValueError("Invalid " + field)
        return None
    return value.strip()


def iso_date(value, field, optional=False):
    if optional and value is None:
        return None
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError("Invalid " + field)
    return date.fromisoformat(value).isoformat()


def normalize(item):
    if not isinstance(item, dict):
        raise ValueError("Invalid badge")
    if item.get("public") is not True or item.get("state") != "accepted" or item.get("is_private_badge") is True:
        return None
    if item.get("earner_path", "").rstrip("/") != "/users/ppsudipta":
        raise ValueError("Badge does not belong to the expected public profile")
    bid = item.get("id")
    if not isinstance(bid, str) or not UUID.fullmatch(bid):
        raise ValueError("Invalid badge identifier")
    template = item.get("badge_template")
    if not isinstance(template, dict):
        raise ValueError("Missing badge template")
    issuer = item.get("issuer") or template.get("issuer") or {}
    entities = issuer.get("entities", [])
    name = next((entry.get("entity", {}).get("name") for entry in entities
                 if entry.get("primary") and entry.get("entity", {}).get("name")), None)
    if name is None and len(entities) == 1:
        name = entities[0].get("entity", {}).get("name")
    image = item.get("image_url") or template.get("image_url")
    if not isinstance(image, str):
        raise ValueError("Missing image URL")
    u = urlsplit(image)
    if u.scheme != "https" or u.netloc != "images.credly.com" or not u.path.startswith("/images/") or u.query or u.fragment:
        raise ValueError("Unexpected badge image URL")
    return {
        "id": bid,
        "name": text(template.get("name"), "name"),
        "issuer": text(name, "issuer"),
        "issued_at": iso_date(item.get("issued_at_date"), "issue date"),
        "expires_at": iso_date(item.get("expires_at_date"), "expiry date", optional=True),
        "category": text(template.get("type_category"), "category", required=False) or "Digital badge",
        "level": text(template.get("level"), "level", required=False),
        "image_url": image,
        "verification_url": "https://www.credly.com/badges/" + bid + "/public_url",
    }


def fetch_json(page):
    url = ENDPOINT if page == 1 else ENDPOINT + "?page=" + str(page)
    req = Request(url, headers={"Accept": "application/json", "User-Agent": "ppsudipta-public-credential-sync/1.0"})
    with urlopen(req, timeout=25) as response:
        final = urlsplit(response.geturl())
        if final.scheme != "https" or final.netloc != "www.credly.com" or final.path != "/users/ppsudipta/badges.json":
            raise ValueError("Unexpected credential feed redirect")
        body = response.read(8 * 1024 * 1024 + 1)
        if len(body) > 8 * 1024 * 1024:
            raise ValueError("Feed response too large")
        if "json" not in response.headers.get("Content-Type", "").lower():
            raise ValueError("Credential feed is not JSON")
        return json.loads(body)


def collect(fetch=fetch_json):
    records = []
    page = 1
    pages = total = None
    while True:
        payload = fetch(page)
        if not isinstance(payload, dict) or not isinstance(payload.get("data"), list):
            raise ValueError("Invalid or unavailable Credly feed")
        meta = payload.get("metadata")
        if not isinstance(meta, dict):
            raise ValueError("Missing pagination metadata")
        if type(meta.get("total_count")) is not int or type(meta.get("total_pages")) is not int or type(meta.get("current_page")) is not int:
            raise ValueError("Invalid pagination metadata")
        if page == 1:
            total = meta["total_count"]
            pages = max(meta["total_pages"], 1)
            if total < 0 or not 0 <= meta["total_pages"] <= MAX_PAGES:
                raise ValueError("Unexpected pagination size")
        if meta["current_page"] != page or meta["total_count"] != total or max(meta["total_pages"], 1) != pages:
            raise ValueError("Feed changed during pagination")
        records.extend(payload["data"])
        if page >= pages:
            break
        page += 1
    if len(records) != total:
        raise ValueError("Incomplete result; previous snapshot kept")
    result = [badge for item in records if (badge := normalize(item)) is not None]
    if len({b["id"] for b in result}) != len(result):
        raise ValueError("Duplicate badge identifier")
    # Certification/validation before learning, then newest issue date and stable ID.
    rank = {"Certification": 0, "Validation": 1, "Learning": 2}
    return sorted(result, key=lambda b: (rank.get(b["category"], 3), -date.fromisoformat(b["issued_at"]).toordinal(), b["id"]), reverse=False)


def category_label(badge):
    return {"Learning": "Training / learning badge", "Validation": "Skill / validation badge",
            "Certification": "Certification"}.get(badge["category"], badge["category"])


def render(badges):
    if not badges:
        return "No public, accepted badges currently listed. [View Credly profile](" + PROFILE + ")."
    h = html.escape
    lines = ['<table>', '<thead><tr><th>Badge</th><th>Credential</th><th>Issuer</th><th>Issued</th></tr></thead>', '<tbody>']
    for b in badges:
        expiry = (" · Expires " + b["expires_at"]) if b["expires_at"] else ""
        lines.append('<tr><td><a href="' + h(b["verification_url"]) + '"><img src="' + h(b["image_url"]) +
                     '" width="64" height="64" alt="' + h(b["name"]) + '"></a></td><td><a href="' +
                     h(b["verification_url"]) + '">' + h(b["name"]) + '</a><br><sub>' +
                     h(category_label(b) + expiry) + '</sub></td><td>' + h(b["issuer"]) + '</td><td>' +
                     h(b["issued_at"]) + '</td></tr>')
    return "\n".join(lines + ["</tbody>", "</table>"])


def replace_region(original, badges):
    if original.count(START) != 1 or original.count(END) != 1 or original.index(START) > original.index(END):
        raise ValueError("Expected exactly one credential region")
    before, remainder = original.split(START)
    _, after = remainder.split(END)
    return before + START + "\n" + render(badges) + "\n" + END + after


def main():
    previous = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    badges = collect()
    if previous.get("version") != 1 or previous.get("profile") != PROFILE:
        raise ValueError("Unexpected snapshot")
    current = previous if previous.get("badges") == badges else {
        "version": 1, "profile": PROFILE, "updated_at": date.today().isoformat(), "badges": badges}
    original = README.read_text(encoding="utf-8")
    publishes = original.count(START) == 1 and original.count(END) == 1 and original.index(START) < original.index(END)
    rendered = replace_region(original, badges) if publishes else None
    # Only after a complete successful fetch do we write. The profile README
    # publishes credentials only when it still carries the marker region.
    JSON_PATH.write_text(json.dumps(current, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if rendered is not None:
        README.write_text(rendered, encoding="utf-8")
    print(f"Validated {len(badges)} public accepted badge(s).")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"Credential synchronization failed; no update will be committed: {error}", file=sys.stderr)
        sys.exit(1)
