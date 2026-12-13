"""Manual: vet a candidate repo (license, activity, Windows asset) -> candidates.json."""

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

ALLOWED = {"MIT","Apache-2.0","BSD-2-Clause","BSD-3-Clause","ISC","MPL-2.0","Unlicense","0BSD"}
repo_full = sys.argv[1].strip().removeprefix("https://github.com/").strip("/")
repo = gh(f"/repos/{repo_full}")
lic = (repo.get("license") or {}).get("spdx_id")
rel = gh(f"/repos/{repo_full}/releases/latest")
win = [a for a in rel.get("assets",[]) if re.search(r"(windows|win64|win32|setup|\.exe$|\.msi$)", a["name"], re.I)]
cand = {"repo":repo_full, "stars":repo.get("stargazers_count"), "license":lic,
        "license_ok": lic in ALLOWED, "pushed_at":repo.get("pushed_at"),
        "description":repo.get("description"), "latest":rel["tag_name"],
        "windows_assets":[{"name":a["name"],"url":a["browser_download_url"],"size":a["size"]} for a in win],
        "labels":{"paid":"TODO","registration":"TODO","api_key":"TODO","online":"TODO"}}
if win:
    dest = ROOT/"downloads_new"; dest.mkdir(exist_ok=True)
    cand["sha256"] = download(win[0]["browser_download_url"], dest/win[0]["name"])
path = ROOT/"candidates.json"
cands = json.loads(path.read_text()) if path.exists() else []
cands = [c for c in cands if c["repo"] != repo_full] + [cand]
path.write_text(json.dumps(cands, indent=1, ensure_ascii=False)+"\n")
print(json.dumps(cand, indent=1, ensure_ascii=False))
if not cand["license_ok"]: print("WARNING: license not in allowlist - do not list without review")
