"""Daily: check listed tools for upstream releases; update tools.json + fetch new mirrors."""

import json, os, re, sys, hashlib, urllib.request, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
def gh(path):
    req = urllib.request.Request("https://api.github.com"+path, headers={"Accept":"application/vnd.github+json","User-Agent":"crossbounty-tool-site"})
    tok = os.environ.get("GITHUB_TOKEN")
    if tok: req.add_header("Authorization", "Bearer "+tok)
    with urllib.request.urlopen(req, timeout=60) as r: return json.load(r)
def download(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent":"crossbounty-tool-site"})
    h = hashlib.sha256()
    with urllib.request.urlopen(req, timeout=300) as r, open(dest,"wb") as f:
        while True:
            chunk = r.read(1<<20)
            if not chunk: break
            f.write(chunk); h.update(chunk)
    return h.hexdigest()

tools = json.loads((ROOT/"tools.json").read_text())
report = []
outdir = ROOT/"downloads_new"; outdir.mkdir(exist_ok=True)
for slug, m in tools.items():
    repo = gh(f"/repos/{m['repo']}")
    m["stars"] = repo.get("stargazers_count", m.get("stars",0))
    rel = gh(f"/repos/{m['repo']}/releases/latest")
    tag = rel["tag_name"]
    total_dl = sum(a.get("download_count",0) for a in rel.get("assets",[]))
    entry = {"slug":slug, "current":m["version"], "latest":tag, "changed": tag != m["version"]}
    if tag != m["version"]:
        pat = re.compile(m["asset_pattern"], re.I)
        asset = next((a for a in rel["assets"] if pat.search(a["name"])), None)
        if not asset:
            entry["error"] = "no asset matching pattern"; report.append(entry); continue
        dest = outdir/asset["name"]
        sha = download(asset["browser_download_url"], dest)
        m.update(version=tag, mirror=asset["name"], sha=sha, updated=rel["published_at"][:10])
        if total_dl: m["downloads"] = total_dl
        entry.update(asset=asset["name"], sha256=sha)
    report.append(entry)
    print(entry)
(ROOT/"tools.json").write_text(json.dumps(tools, indent=1, ensure_ascii=False)+"\n")
(ROOT/"update-report.json").write_text(json.dumps(report, indent=1)+"\n")
print("changed:", [r["slug"] for r in report if r["changed"]])
