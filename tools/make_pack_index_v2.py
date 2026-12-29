#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_pack_index_v2.py -- (15 Dec 2026, round 89) A FIXED ADDRESS FOR THE NEWEST STARTER PACK.

v2 (29 Dec 2026, round 145): the page has the icon of the Statisticles (icons/), as every page of the site does.

Roger, 15 Dec 2026, 09:55: "I think we need to concentrate on letting them download the programs from Statisticles.com
and list GitHub as a backup".  The download page of Statisticles.com links to the Prime Loader and the Data Loader by
their folders on the repository's web pages (.../prime-loader/ and .../data-loader/), whose index.html, written by each
page's build, sends the browser on to the current page, so that the link never changes.  The starter pack had no such
address: its file name carries its version (HP_Prime_Statistics_Starter_Pack_v42.zip).  This tool writes
starter-pack/index.html, which sends the browser on to the one pack in starter-pack/, so that

    https://metcalfdds.github.io/hp-prime-statistics/starter-pack/

always downloads the newest pack.  Run it after each new pack, when the older zip has been moved out of starter-pack/;
tools/current_check_v3.py (C6) fails when the page names another file than the pack.  It stops unless starter-pack/
holds exactly one pack.

    python3 tools/make_pack_index_v2.py            from the repository's root
    python3 tools/make_pack_index_v2.py --root DIR  another copy of the repository
"""
import glob, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if '--root' in sys.argv:
    ROOT = os.path.abspath(sys.argv[sys.argv.index('--root') + 1])
packs = sorted(glob.glob(os.path.join(ROOT, 'starter-pack', 'HP_Prime_Statistics_Starter_Pack_v*.zip')))
if len(packs) != 1:
    sys.exit('make_pack_index_v2: starter-pack/ must hold exactly one pack, and it holds %d: %s'
             % (len(packs), ', '.join(os.path.basename(p) for p in packs) or 'none'))
NAME = os.path.basename(packs[0])
VER = NAME[len('HP_Prime_Statistics_Starter_Pack_'):-len('.zip')]
PAGE = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>HP Prime Statistics starter pack</title>
<link rel="icon" type="image/png" sizes="32x32" href="../icons/favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="../icons/android-icon-192.png">
<link rel="apple-touch-icon" sizes="180x180" href="../icons/apple-touch-icon.png">
<meta http-equiv="refresh" content="0; url=%(name)s">
<link rel="canonical" href="https://metcalfdds.github.io/hp-prime-statistics/starter-pack/%(name)s">
<style>body{font:16px/1.5 system-ui,sans-serif;margin:2rem;color:#172033;background:#f6f8fb}@media (prefers-color-scheme:dark){body{color:#e8edf6;background:#0f1420}a{color:#7d9cff}}</style>
</head>
<body>
<!-- Written by tools/make_pack_index_v2.py: sends the browser on to the newest starter pack, so the address .../starter-pack/ never changes. -->
<h1>HP Prime Statistics starter pack</h1>
<p>The download of the newest starter pack, %(ver)s, should start by itself, and the file will be in your Downloads folder. If it does not start, click its name: <a href="%(name)s">%(name)s</a>.</p>
<p>The steps for using it are in the file READ_ME_FIRST.txt inside the zip, and the HP Prime Loader can do the copying for you: <a href="../prime-loader/">open the HP Prime Loader</a>.</p>
</body>
</html>
''' % {'name': NAME, 'ver': VER}
out = os.path.join(ROOT, 'starter-pack', 'index.html')
with open(out, 'w', encoding='utf-8', newline='\n') as f:
    f.write(PAGE)
print('make_pack_index_v2: wrote %s, which sends the browser on to %s' % (os.path.relpath(out, ROOT), NAME))
