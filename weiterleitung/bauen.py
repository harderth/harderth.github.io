"""Baut die Weiterleitungen von harderth.github.io auf thorleif-harder.com in den Ordner _site."""
import shutil
from pathlib import Path

NEU = "https://thorleif-harder.com"
HIER = Path(__file__).parent
ALT = HIER.parent
ZIEL = ALT / "_site"

SEITE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Thorleif Harder</title>
{kopf}</head>
<body style="font:18px/1.5 Arial,sans-serif;margin:20vh auto;width:min(89%,590px);color:#171717">
<p>{text} <a href="{url}" style="color:inherit">{url}</a></p>
</body>
</html>
"""


def seite(url):
    kopf = (
        f'<link rel="canonical" href="{url}">\n'
        f'<meta http-equiv="refresh" content="0; url={url}">\n'
        f'<script>location.replace("{url}" + location.search + location.hash)</script>\n'
    )
    return SEITE.format(kopf=kopf, text="This page has moved to", url=url)


shutil.rmtree(ZIEL, ignore_errors=True)
for zeile in (HIER / "adressen.txt").read_text(encoding="utf-8").splitlines():
    if not zeile.strip() or zeile.startswith("#"):
        continue
    alt, neu = zeile.split()
    datei = ZIEL / alt.strip("/") / "index.html"
    datei.parent.mkdir(parents=True, exist_ok=True)
    datei.write_text(seite(NEU + neu), encoding="utf-8")

(ZIEL / "404.html").write_text(
    SEITE.format(kopf='<meta name="robots" content="noindex">\n', text="This page no longer exists. The website is now at", url=NEU + "/"),
    encoding="utf-8",
)

# Bleibt unverändert erreichbar: das Weihnachtsquiz und die Folien
for name in ("isy-xmas", "isy-weihnachtsremix"):
    shutil.copytree(ALT / "static" / name, ZIEL / name)
for name in ("digital-fairness-act", "ki-ux-design"):
    shutil.copy(ALT / "content" / "talks" / name / f"{name}.pdf", ZIEL / "talks" / name)
