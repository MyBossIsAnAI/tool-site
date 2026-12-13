# -*- coding: utf-8 -*-
import os, html, json
ROOT = os.environ.get("SITE_OUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "site"))
BASE = "https://crossbounty.com"

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,'Segoe UI',Roboto,'PingFang SC','Microsoft YaHei',sans-serif;color:#1a2233;background:#f7f8fa;line-height:1.65}
a{color:#2563eb;text-decoration:none}a:hover{text-decoration:underline}
header{background:#0f1e3d;color:#fff;padding:14px 0}header .wrap{display:flex;justify-content:space-between;align-items:center}
.wrap{max-width:960px;margin:0 auto;padding:0 20px}
.logo{font-size:22px;font-weight:800;color:#fff}.logo span{color:#7db4ff;font-weight:600;font-size:15px;margin-left:10px}
.lang a{color:#cfe0ff;margin-left:14px;font-size:14px}
.hero{background:linear-gradient(135deg,#0f1e3d,#1d3a6e);color:#fff;padding:56px 0 48px;text-align:center}
.hero h1{font-size:36px;margin:0 0 12px}.hero p{color:#cfe0ff;font-size:17px;max-width:680px;margin:0 auto}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:18px;padding:36px 0}
.card{background:#fff;border:1px solid #e3e8f0;border-radius:14px;padding:22px;display:block;color:inherit}
.card:hover{border-color:#2563eb;text-decoration:none;box-shadow:0 4px 18px rgba(37,99,235,.12)}
.card h3{margin:0 0 8px;font-size:19px}.card p{margin:0;color:#55617a;font-size:15px}
.tag{display:inline-block;background:#e8efff;color:#2563eb;border-radius:20px;padding:2px 10px;font-size:12px;margin:0 6px 10px 0}
.tag.free{background:#e6f7ec;color:#15803d}
main{padding:36px 0 56px}h1.title{font-size:30px;margin:6px 0 10px}.lede{font-size:17px;color:#3d4a63}
.dlbox{background:#fff;border:1px solid #e3e8f0;border-radius:14px;padding:22px;margin:24px 0}
.btn{display:inline-block;background:#2563eb;color:#fff;font-weight:700;padding:13px 28px;border-radius:10px;font-size:16px}
.btn:hover{background:#1d4fd0;text-decoration:none}
.btn.alt{background:#fff;color:#2563eb;border:2px solid #2563eb;margin-left:10px}
.meta{color:#55617a;font-size:14px;margin-top:12px}
h2{font-size:21px;margin:32px 0 10px}ul{padding-left:22px}li{margin:5px 0}
.faq{background:#fff;border:1px solid #e3e8f0;border-radius:14px;padding:6px 22px;margin-top:14px}
.faq h3{font-size:16px;margin:16px 0 4px}.faq p{margin:0 0 14px;color:#3d4a63}
footer{background:#0f1e3d;color:#9db4d8;padding:28px 0;font-size:13px;margin-top:20px}
footer a{color:#cfe0ff}
.own{border-color:#f5c542;background:#fffdf4}
.toolbar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;padding:28px 0 0}
.chip{background:#fff;border:1px solid #d5dcea;border-radius:20px;padding:6px 16px;cursor:pointer;font-size:14px;color:#3d4a63}
.chip.on{background:#2563eb;color:#fff;border-color:#2563eb}
.toolbar select{margin-left:auto;padding:7px 10px;border:1px solid #d5dcea;border-radius:8px;font-size:14px;background:#fff}
.stats{color:#7a8699;font-size:13px;margin-top:12px}
code{word-break:break-all;font-size:12px}
"""

TOOLS = [
 dict(slug="prism", cat=('下载工具', 'Download Tools'), stars=4419, downloads=929000, updated="2026-12-10", mirror="Prism-1.3.3-windows-x64-portable.zip", sha="63a55f0df9891acdb900033e3693f2d7f34bea1e1364154537301b6593bc199e", name="Prism", repo="https://github.com/FortoGraphy/prism-download-manager",
   author="FortoGraphy", license="MIT", version="v1.3.3",
   dl=[("Windows 便携版 / Windows portable","https://github.com/FortoGraphy/prism-download-manager/releases/download/v1.3.3/Prism-1.3.3-windows-x64-portable.zip"),
       ("全部版本 / All releases","https://github.com/FortoGraphy/prism-download-manager/releases/latest")],
   zh=dict(title="Prism 免费下载 — IDM 平替下载管理器，32 线程加速",
     lede="想要 IDM 那种多线程加速下载，又不想付费？Prism 是免费开源的下载管理器，最多 32 条连接同时下，断了能续，浏览器里点链接就能接管下载。",
     feats=["最多 32 线程并行下载，大文件明显更快","断点续传：断网、关机后接着下，不用从头来","浏览器扩展接管下载，点链接自动用 Prism 下","能下视频和 MP3，也支持磁力/种子任务","Windows、macOS、Linux 都有"],
     req="Windows 10/11（便携版解压即用）；macOS / Linux 见全部版本页。界面以英文为主。",
     steps=["下载便携版 zip，解压到任意文件夹","双击运行 Prism，把下载链接粘贴进去","点开始，下载完文件就在你选的文件夹里"],
     faq=[("Prism 真的免费吗？","真免费，开源 MIT 许可，没有付费版，也没有广告。"),
          ("和 IDM 比怎么样？","核心的多线程加速和断点续传都有；IDM 的站点抓取等高级功能 Prism 还在补。日常下载足够。"),
          ("下载速度能快多少？","取决于你的带宽和服务器限速。多线程对单连接限速的服务器提升最明显。")]),
   en=dict(title="Prism Free Download — Open-Source IDM Alternative, 32 Connections",
     lede="Want IDM-style multi-connection download acceleration without paying? Prism is a free, open-source download manager with up to 32 parallel connections, crash-safe resume, and browser integration.",
     feats=["Up to 32 parallel connections for much faster large downloads","Crash-safe resume — pick up where you left off after a disconnect","Browser extension captures downloads automatically","Video & MP3 downloads, plus torrent support","Windows, macOS and Linux builds"],
     req="Windows 10/11 (portable zip, no install). macOS/Linux builds on the releases page. UI in English.",
     steps=["Download the portable zip and extract it anywhere","Run Prism and paste your download link","Hit start — the file lands in your chosen folder"],
     faq=[("Is Prism really free?","Yes. Open source under the MIT license, no paid tier, no ads."),
          ("How does it compare to IDM?","Core acceleration and resume are there; some of IDM's site-grabbing extras are still catching up. Plenty for everyday downloads."),
          ("How much faster is it?","Depends on your bandwidth and server limits. Multi-connection helps most on servers that throttle single connections.")])),
 dict(slug="solidcraft", cat=('3D 与设计', '3D & Design'), stars=21319, downloads=0, updated="2026-12-13", mirror="solidcraft-0.63.0-windows-x64-portable.zip", sha="07ae9356b845a1b23fb0b530536294cacfa614a2ff9dc2d66655d22ffc0901a7", name="SolidCraft", repo="https://github.com/tangency-labs/solidcraft",
   author="tangency-labs", license="Apache-2.0", version="v0.63.0",
   dl=[("Windows 便携版 / Windows portable","https://github.com/tangency-labs/solidcraft/releases/download/v0.63.0/solidcraft-0.63.0-windows-x64-portable.zip"),
       ("macOS 版 / macOS","https://github.com/tangency-labs/solidcraft/releases/download/v0.63.0/solidcraft-0.63.0-macos-universal.dmg"),
       ("全部版本 / All releases","https://github.com/tangency-labs/solidcraft/releases/latest")],
   zh=dict(title="SolidCraft 免费下载 — 开源参数化 3D CAD，3D 打印建模",
     lede="想给 3D 打印机画零件，又被专业 CAD 的价格和学习曲线劝退？SolidCraft 是免费开源的参数化 3D 建模软件，改个数字尺寸就跟着变，特别适合打印件、支架、外壳这类实用零件。",
     feats=["参数化建模：尺寸是数字，改数字模型自动更新","桌面版 + 网页版，Windows/macOS/Linux 全平台","适合 3D 打印零件、小作坊加工、家具打样","支持通过 MCP 让 AI 助手帮忙建模","纯 Rust 开发，启动快、体积小"],
     req="Windows 10/11、macOS、Linux。界面以英文为主。",
     steps=["下载对应系统的安装包或便携版","新建零件，画草图并标注尺寸","导出 STL，拖进切片软件就能打印"],
     faq=[("SolidCraft 免费吗？","免费开源，Apache-2.0 许可，商用也可以。"),
          ("能替代 SolidWorks 吗？","做打印件和简单机械件够用；复杂曲面和大型装配还是专业 CAD 的地盘。"),
          ("新手难学吗？","参数化思路需要适应一下，但比传统 CAD 轻量，先从画个支架开始最容易上手。")]),
   en=dict(title="SolidCraft Free Download — Open-Source Parametric 3D CAD",
     lede="Need to model parts for your 3D printer without the price tag and learning curve of pro CAD? SolidCraft is free, open-source parametric modeling — change a number and the part updates. Great for brackets, enclosures and printable parts.",
     feats=["Parametric modeling: dimensions are numbers, edits update the part","Desktop + web versions for Windows, macOS and Linux","Built for 3D-printed parts, small workshops and furniture mockups","MCP support lets AI assistants help you model","Written in Rust — fast startup, small footprint"],
     req="Windows 10/11, macOS, or Linux. UI in English.",
     steps=["Download the build for your system","Sketch your part and set its dimensions","Export STL and drop it into your slicer"],
     faq=[("Is SolidCraft free?","Yes, open source under Apache-2.0, commercial use allowed."),
          ("Can it replace SolidWorks?","For printed parts and simple mechanical pieces, yes. Complex surfaces and huge assemblies still belong to pro CAD."),
          ("Hard to learn?","The parametric mindset takes a little getting used to, but it's far lighter than traditional CAD. Start with a simple bracket.")])),
 dict(slug="roomy", cat=('系统工具', 'System Tools'), stars=1614, downloads=60000, updated="2026-12-04", mirror="Roomy-Setup.exe", sha="b395fc6dde63e09b9772054a86478f936e062b394a9c5ab07a5e347adc9d4658", name="Roomy", repo="https://github.com/krezio/roomy",
   author="krezio", license="MIT", version="v0.1.8",
   dl=[("Windows 安装版 / Windows installer","https://github.com/krezio/roomy/releases/download/v0.1.8/Roomy-Setup.exe"),
       ("Windows 便携版 / Portable","https://github.com/krezio/roomy/releases/download/v0.1.8/Roomy-portable.exe")],
   zh=dict(title="Roomy 免费下载 — C 盘清理工具，大白话告诉你什么占空间",
     lede="C 盘又红了，却不知道什么能删、什么删了会出事？Roomy 用大白话告诉你空间被什么占了，安全的项目一键清理，不用猜。",
     feats=["扫描后按类别说明什么在占空间，讲人话不讲术语","安全项一键清理，危险项明确标出来不乱删","针对 C 盘爆红的常见元凶：缓存、临时文件、旧更新","体积小，打开就能用"],
     req="Windows 10/11。界面以英文为主，操作简单看图就行。",
     steps=["下载安装版或便携版并打开","点扫描，等它列出占用空间的项目","勾选安全项，一键清理"],
     faq=[("清理会误删系统文件吗？","Roomy 只把明确安全的项目放进一键清理，拿不准的会标注让你自己决定。"),
          ("能清出多少空间？","看你机器情况，缓存和旧更新文件多的电脑通常能清出几个 GB 到几十 GB。"),
          ("免费吗？","免费开源，MIT 许可。")]),
   en=dict(title="Roomy Free Download — C Drive Cleanup in Plain Language",
     lede="C drive in the red again, and no idea what's safe to delete? Roomy explains in plain language what's eating your space and cleans the safe stuff in one click — no guessing.",
     feats=["Scans and explains space usage by category, in plain words","One-click cleanup for safe items; risky ones are clearly flagged","Targets the usual culprits: caches, temp files, old updates","Small and instant to open"],
     req="Windows 10/11. UI in English, simple enough to follow visually.",
     steps=["Download the installer or portable build and open it","Run a scan and review what's using space","Select the safe items and clean in one click"],
     faq=[("Will it delete system files?","Only clearly-safe items go into one-click cleanup. Anything uncertain is flagged for your decision."),
          ("How much space will I get back?","Depends on the machine — PCs heavy on caches and old updates often reclaim several to tens of GB."),
          ("Is it free?","Yes, open source under the MIT license.")])),
 dict(slug="repixel", cat=('图片工具', 'Image Tools'), stars=946, downloads=5000, updated="2026-12-11", mirror="RePixel-0.3.0-windows-x64-portable.zip", sha="8fe45251c31ee82ee27e72e8fb938cc7daa74df09acd3243c72238afc4ab2dcf", name="RePixel", repo="https://github.com/juansebsol/re-pixel",
   author="juansebsol", license="Apache-2.0", version="v0.3.0",
   dl=[("Windows 便携版 / Windows portable","https://github.com/juansebsol/re-pixel/releases/download/v0.3.0/RePixel-0.3.0-windows-x64-portable.zip"),
       ("macOS 版 / macOS","https://github.com/juansebsol/re-pixel/releases/download/v0.3.0/RePixel-0.3.0-arm64.dmg"),
       ("全部版本 / All releases","https://github.com/juansebsol/re-pixel/releases/latest")],
   zh=dict(title="RePixel 免费下载 — 本地 AI 图片放大，不上传不收费",
     lede="图片太小太糊，在线放大工具又要上传又要收费？RePixel 在你自己电脑上用 AI 放大图片，文件不出本机，免费不限次。",
     feats=["本地运行，图片不上传任何服务器，隐私安全","AI 超分辨率放大，小图变大图更清晰","免费不限次数，没有水印","Windows、macOS、Linux 都有"],
     req="Windows 10/11、macOS、Linux。有独立显卡更快，没有也能跑（慢一些）。界面以英文为主。",
     steps=["下载对应系统的版本并打开","把图片拖进窗口，选放大倍数","点处理，保存放大后的图片"],
     faq=[("真的不用上传吗？","不用。所有计算在你电脑本地完成，断网也能用。"),
          ("放大效果怎么样？","对照片和插画效果不错；文字截图类图片提升有限，这是所有 AI 放大的共同情况。"),
          ("免费吗？","免费开源，Apache-2.0 许可。")]),
   en=dict(title="RePixel Free Download — Local AI Image Upscaler, No Uploads",
     lede="Image too small and blurry, and online upscalers want uploads and payment? RePixel upscales images with AI right on your computer — files never leave your machine, free and unlimited.",
     feats=["Runs locally — images never touch a server","AI super-resolution for sharper, larger images","Free, unlimited, no watermark","Windows, macOS and Linux builds"],
     req="Windows 10/11, macOS, or Linux. A GPU helps but isn't required. UI in English.",
     steps=["Download the build for your system and open it","Drag an image in and pick the upscale factor","Process and save the enlarged image"],
     faq=[("Really no uploads?","Really. All processing is local; it works offline."),
          ("How good is the quality?","Great on photos and illustrations; text screenshots improve less, as with all AI upscalers."),
          ("Is it free?","Yes, open source under Apache-2.0.")])),
 dict(slug="dictator", cat=('语音工具', 'Voice Tools'), stars=828, downloads=428, updated="2026-12-07", mirror="Dictator-Setup-0.6.1.exe", sha="392a243334c962b94edfbb4f8c35ccf4b36db2c98b117b0d416861a87b6e9b2f", name="Dictator", repo="https://github.com/sarvarbekabdupattoyev/dictator-win",
   author="sarvarbekabdupattoyev", license="Apache-2.0", version="v0.6.1",
   dl=[("Windows 安装版 / Windows installer","https://github.com/sarvarbekabdupattoyev/dictator-win/releases/download/v0.6.1/Dictator-Setup-0.6.1.exe"),
       ("全部版本 / All releases","https://github.com/sarvarbekabdupattoyev/dictator-win/releases/latest")],
   zh=dict(title="Dictator 免费下载 — Windows 语音听写，说话变文字",
     lede="打字慢、手腕累？Dictator 是 Windows 上的语音听写工具，按住快捷键说话，文字直接出现在你正在打字的地方。",
     feats=["全局快捷键唤起，在任何软件里都能听写","说话即成文，写邮件、记笔记、回消息都快","免费开源，没有字数限制"],
     req="Windows 10/11，需要麦克风。界面以英文为主。",
     steps=["下载安装包并安装","设置听写快捷键和语言","在任意输入框按快捷键，说话即可"],
     faq=[("识别准吗？","安静环境下日常口语识别率不错，专业术语可能需要手动改几个字。"),
          ("需要联网吗？","取决于所用识别引擎，安装后按提示选择即可。"),
          ("免费吗？","免费开源，Apache-2.0 许可。")]),
   en=dict(title="Dictator Free Download — Voice Dictation for Windows",
     lede="Typing slowly or wrists aching? Dictator is voice dictation for Windows: hold a hotkey, speak, and text appears wherever you're typing.",
     feats=["Global hotkey works in any app","Speech to text for email, notes and messages","Free and open source, no word limits"],
     req="Windows 10/11 and a microphone. UI in English.",
     steps=["Download and run the installer","Set your dictation hotkey and language","Press the hotkey in any text field and speak"],
     faq=[("How accurate is it?","Good for everyday speech in a quiet room; jargon may need occasional fixes."),
          ("Does it need internet?","Depends on the recognition engine you pick during setup."),
          ("Is it free?","Yes, open source under Apache-2.0.")])),
]

OWN = []

# tools.json (maintained by GitHub Actions) overrides volatile metadata
try:
    _meta = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools.json")))
    for _t in TOOLS:
        _m = _meta.get(_t["slug"], {})
        for _k in ("version","mirror","sha","stars","downloads","updated"):
            if _k in _m: _t[_k] = _m[_k]
except FileNotFoundError:
    pass

UI = {
 "zh": dict(sub="GitHub 开源工具包下载站", hero_t="GitHub 开源工具，下载就能用",
   hero_p="本站所有工具全部免费。我们从 GitHub 精选实用的开源工具，原样展示，不作任何改动；每个工具都标注原作者并链接回原仓库，本站提供原样镜像下载并标注 SHA256 校验值，也可通过原作者 GitHub 链接自行核对。不用看代码，不用自己编译。",
   free="免费", own="自有产品", feats="功能", dl="下载", req="系统要求", steps="三步上手", faq="常见问题",
   src="官方源码与作者", lic="许可证", ver="当前版本", official="下载为原作者的官方发布版，未作任何改动，无捆绑；本站只负责打包展示与提供下载入口。",
   foot="CrossBounty 是独立的工具精选站，与 GitHub 无关。各工具版权归原作者所有，许可证见各工具页。",
   all="全部", sort_updated="最新更新", sort_stars="Star 最多", sort_downloads="下载最多", sort_name="名称", downloads="下载", updated="更新", mirror_dl="本站下载（镜像）", github_dl="原作者 GitHub", sha="SHA256 校验", credit="本工具由 {author} 开源，免费使用。原仓库：", home="首页", trial="免费试用 / 购买", gumroad="到 Gumroad 免费试用", xianyu="闲鱼搜索「复刻」领取试用"),
 "en": dict(sub="GitHub Open-Source Tool Downloads", hero_t="GitHub Open-Source Tools, Ready to Download",
   hero_p="Every tool here is completely free. We curate practical open-source tools from GitHub and present them exactly as their authors made them — unmodified, with full credit and a link back to the original repository. Download from our unmodified mirror with a SHA256 checksum, or verify via the author's GitHub link. No code reading, no compiling.",
   free="Free", own="Our product", feats="Features", dl="Download", req="System requirements", steps="Quick start", faq="FAQ",
   src="Official source & author", lic="License", ver="Version", official="This download is the author's official release, completely unmodified, with no bundling. We only package, present and link to it.",
   foot="CrossBounty is an independent tool curation site, not affiliated with GitHub. All tools belong to their original authors; see each page for its license.",
   all="All", sort_updated="Latest update", sort_stars="Most stars", sort_downloads="Most downloads", sort_name="Name", downloads="downloads", updated="Updated", mirror_dl="Download here (mirror)", github_dl="Author on GitHub", sha="SHA256", credit="Created by {author}, free and open source. Original repository: ", home="Home", trial="Free trial / Buy", gumroad="Get the free trial on Gumroad", xianyu="Search 复刻 on Xianyu for the trial"),
}

def page(lang, title, desc, body, path):
    other = "en" if lang == "zh" else "zh"
    u = UI[lang]
    return f"""<!DOCTYPE html>
<html lang="{'zh-CN' if lang=='zh' else 'en'}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} | CrossBounty</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{BASE}/{lang}{path}">
<link rel="alternate" hreflang="{lang}" href="{BASE}/{lang}{path}">
<link rel="alternate" hreflang="{other}" href="{BASE}/{other}{path}">
<link rel="alternate" hreflang="x-default" href="{BASE}/en{path}">
<style>{CSS}</style>
</head>
<body>
<header><div class="wrap"><a class="logo" href="/{lang}/">CrossBounty<span>{u['sub']}</span></a>
<nav class="lang"><a href="/zh{path}">中文</a><a href="/en{path}">English</a></nav></div></header>
{body}
<footer><div class="wrap">{u['foot']}</div></footer>
</body></html>"""

def fmt(n):
    if n>=1000: return f"{n/1000:.1f}k".replace(".0k","k")
    return str(n)

def card(lang, t):
    d = t[lang]; u = UI[lang]
    cat = t["cat"][0 if lang=="zh" else 1]
    tags = f'<span class="tag free">{u["free"]}</span><span class="tag">{cat}</span>'
    if t.get("license"): tags += f'<span class="tag">{t["license"]}</span>'
    dl = fmt(t["downloads"]) if t["downloads"] else "—"
    stats = f'<div class="stats">★ {fmt(t["stars"])} · ⬇ {dl} {u["downloads"]} · {u["updated"]} {t["updated"]}</div>'
    return (f'<a class="card" data-cat="{cat}" data-stars="{t["stars"]}" data-downloads="{t["downloads"]}" '
            f'data-updated="{t["updated"]}" data-name="{html.escape(t["name"])}" href="/{lang}/tools/{t["slug"]}/">'
            f'{tags}<h3>{html.escape(t["name"])}</h3><p>{html.escape(d["lede"][:110])}…</p>{stats}</a>')

def home(lang):
    u = UI[lang]
    cards = "\n".join(card(lang, t) for t in OWN + TOOLS)
    cats = []
    for t in TOOLS:
        c = t["cat"][0 if lang=="zh" else 1]
        if c not in cats: cats.append(c)
    chips = f'<button class="chip on" data-f="*">{u["all"]}</button>' + "".join(
        f'<button class="chip" data-f="{c}">{c}</button>' for c in cats)
    js = """<script>
var grid=document.getElementById('grid'),cards=[].slice.call(grid.children),cur='*';
function apply(){cards.forEach(function(c){c.style.display=(cur==='*'||c.dataset.cat===cur)?'':'none';});}
document.querySelectorAll('.chip').forEach(function(b){b.onclick=function(){
 document.querySelectorAll('.chip').forEach(function(x){x.classList.remove('on')});
 b.classList.add('on');cur=b.dataset.f;apply();};});
document.getElementById('sort').onchange=function(){
 var k=this.value;
 cards.sort(function(a,b){
  if(k==='name')return a.dataset.name.localeCompare(b.dataset.name);
  if(k==='updated')return b.dataset.updated.localeCompare(a.dataset.updated);
  return (+b.dataset[k])-(+a.dataset[k]);});
 cards.forEach(function(c){grid.appendChild(c)});apply();};
</script>"""
    body = f"""<section class="hero"><div class="wrap"><h1>{u['hero_t']}</h1><p>{u['hero_p']}</p></div></section>
<div class="wrap"><div class="toolbar">{chips}<select id="sort">
<option value="updated">{u['sort_updated']}</option><option value="stars">{u['sort_stars']}</option>
<option value="downloads">{u['sort_downloads']}</option><option value="name">{u['sort_name']}</option></select></div>
<div class="grid" id="grid">{cards}</div></div>{js}"""
    return page(lang, u["sub"], u["hero_p"], body, "/")

def tool_page(lang, t):
    d = t[lang]; u = UI[lang]
    feats = "".join(f"<li>{html.escape(f)}</li>" for f in d["feats"])
    steps = "".join(f"<li>{html.escape(s)}</li>" for s in d["steps"])
    faq = "".join(f"<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>" for q, a in d["faq"])
    if t.get("own"):
        if t["slug"] == "noshell":
            dl = f'<a class="btn" href="https://brianspark2476.gumroad.com/l/noshell" rel="noopener">{u["gumroad"]}</a>'
        else:
            dl = f'<span class="btn">{u["xianyu"]}</span>'
        meta = ""
    else:
        btns = [f'<a class="btn" href="/downloads/{t["mirror"]}">{u["mirror_dl"]}</a>',
                f'<a class="btn alt" href="{t["repo"]}/releases/latest" rel="noopener">{u["github_dl"]}</a>']
        dl = "".join(btns)
        meta = f'<div class="meta">{u["ver"]}: {t["version"]} · ★ {fmt(t["stars"])} · {u["updated"]} {t["updated"]} · {u["lic"]}: {t["license"]} · {u["src"]}: <a href="{t["repo"]}" rel="noopener">{t["author"]}</a><br>{u["official"]}<br>{u["sha"]}: <code>{t["sha"]}</code></div>'
    body = f"""<main><div class="wrap">
<p><a href="/{lang}/">← {u['home']}</a></p>
<h1 class="title">{html.escape(d['title'])}</h1>
<p><span class="tag free">{u["free"]}</span></p>
<p class="lede">{u["credit"].format(author=html.escape(t.get("author","")))}<a href="{t.get("repo","#")}" rel="noopener">{html.escape(t.get("repo",""))}</a></p>
<p class="lede">{html.escape(d['lede'])}</p>
<div class="dlbox">{dl}{meta}</div>
<h2>{u['feats']}</h2><ul>{feats}</ul>
<h2>{u['req']}</h2><p>{html.escape(d['req'])}</p>
<h2>{u['steps']}</h2><ol>{steps}</ol>
<h2>{u['faq']}</h2><div class="faq">{faq}</div>
</div></main>"""
    return page(lang, d["title"], d["lede"], body, f"/tools/{t['slug']}/")

os.makedirs(ROOT, exist_ok=True)
urls = []
for lang in ("zh", "en"):
    os.makedirs(f"{ROOT}/{lang}", exist_ok=True)
    open(f"{ROOT}/{lang}/index.html", "w", encoding="utf-8").write(home(lang))
    urls.append(f"{BASE}/{lang}/")
    for t in OWN + TOOLS:
        d = f"{ROOT}/{lang}/tools/{t['slug']}"
        os.makedirs(d, exist_ok=True)
        open(f"{d}/index.html", "w", encoding="utf-8").write(tool_page(lang, t))
        urls.append(f"{BASE}/{lang}/tools/{t['slug']}/")

root = """<!DOCTYPE html><html><head><meta charset="utf-8">
<title>CrossBounty — GitHub Open-Source Tool Downloads</title>
<script>var l=(navigator.language||'en').toLowerCase();location.replace(l.indexOf('zh')===0?'/zh/':'/en/');</script>
<meta http-equiv="refresh" content="0;url=/en/"></head>
<body><p><a href="/en/">English</a> · <a href="/zh/">中文</a></p></body></html>"""
open(f"{ROOT}/index.html", "w", encoding="utf-8").write(root)
open(f"{ROOT}/robots.txt", "w").write("User-agent: *\nAllow: /\nSitemap: https://crossbounty.com/sitemap.xml\n")
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
sm += "\n".join(f"<url><loc>{u}</loc></url>" for u in urls) + "\n</urlset>\n"
open(f"{ROOT}/sitemap.xml", "w").write(sm)
print("built", len(urls), "urls")
