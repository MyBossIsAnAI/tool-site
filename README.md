# CrossBounty tool site pipeline

Static bilingual site (crossbounty.com) listing free open-source tools, unmodified,
with author credit and SHA256-verified mirror downloads.

- `build.py` renders the site into `site/`; volatile metadata lives in `tools.json`.
- Workflow **daily-update** (06:17 ET + manual): checks each listed tool's upstream
  releases; on a new version downloads the official Windows asset, hashes it,
  updates `tools.json`, rebuilds, commits, and uploads site+mirrors as an artifact.
- Workflow **add-tool** (manual, input owner/repo): vets license (allowlist),
  activity and Windows asset, hashes it, records `candidates.json`. Page copy is
  written by a human/agent before listing; labels (paid/registration/API key/online)
  must be filled in.
- Deploy: no server secrets in Actions. Muse pulls this repo, takes any new mirror
  from the artifact/upstream, and deploys site+downloads to the Oracle server.
  The license service (lic.crossbounty.com) is separate and untouched.
