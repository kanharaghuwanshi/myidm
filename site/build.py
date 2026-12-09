"""Builds the static MyIDM website into ../website from layout.html, pages/*.html and release.json.

Run after changing a page or making a release:  python site/build.py
Each page starts with a JSON comment:  <!-- {"title": "...", "description": "...", "nav": "download"} -->
Values from release.json are written as {{name}} in pages (for example {{version}}, {{win_exe_url}}).
"""
import json
import pathlib
import re

here = pathlib.Path(__file__).resolve().parent
out = here.parent / "website"
site = "https://myidm.vercel.app"

release = json.loads((here / "release.json").read_text(encoding="utf-8"))
base = f"https://github.com/kanharaghuwanshi/myidm/releases/download/v{release['version']}/"
for key in ("win_exe", "win_zip", "apk", "ext_zip"):
    release[f"{key}_url"] = base + release[key]

NAV = [("features", "/features", "Features"), ("download", "/download", "Download"), ("android", "/android", "Android"),
       ("extension", "/extension", "Browser extension"), ("changelog", "/changelog", "Release notes"), ("faq", "/faq", "FAQ")]

layout = (here / "layout.html").read_text(encoding="utf-8")


def fill(text: str, values: dict) -> str:
    def repl(m):
        key = m.group(1)
        if key not in values:
            raise KeyError(f"unknown placeholder {{{{{key}}}}}")
        return str(values[key])
    return re.sub(r"\{\{(\w+)\}\}", repl, text)


for page in sorted((here / "pages").glob("*.html")):
    raw = page.read_text(encoding="utf-8")
    m = re.match(r"\s*<!--\s*(\{.*?\})\s*-->\s*", raw, re.S)
    if not m:
        raise SystemExit(f"{page.name}: missing front matter")
    meta = json.loads(m.group(1))
    body = fill(raw[m.end():], release)
    name = page.stem
    path = "/" if name == "index" else f"/{name}"
    nav = "\n      ".join(
        f'<a href="{href}"{" aria-current=\"page\"" if key == meta.get("nav") else ""}>{label}</a>'
        for key, href, label in NAV)
    html = fill(layout, {**release, "title": meta["title"], "description": meta["description"],
                         "nav": nav, "content": body.rstrip(), "site": site, "path": path})
    (out / f"{name}.html").write_text(html, encoding="utf-8", newline="\n")
    print("built", f"{name}.html")
