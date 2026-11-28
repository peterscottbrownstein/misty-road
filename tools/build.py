#!/usr/bin/env python3
"""Rebuild the installable phone app (index.html) from ../mist-road.html.
Run: python3 build.py   then bump VERSION so phones pick up the update."""
import pathlib, re, hashlib
here = pathlib.Path(__file__).parent
src = (here / 'mist-road.html').read_text()
src = src.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
title = re.search(r'<title>.*?</title>\n', src).group(0)
body = src.replace(title, '', 1)
VERSION = hashlib.sha1(src.encode()).hexdigest()[:10]
head = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover,user-scalable=no">
{title}<meta name="description" content="A night journey for learning the five conflict modes and their impact on Self and Relationship.">
<meta name="theme-color" content="#08071c">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Mist Road">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="icon" type="image/png" sizes="32x32" href="icons/favicon-32.png">
<link rel="icon" type="image/png" sizes="64x64" href="icons/favicon-64.png">
<style>html,body{{margin:0;height:100%;background:#08071c;overscroll-behavior:none}}[hidden]{{display:none!important}}</style>
</head>
<body>
'''
tail = '''
<script>
if('serviceWorker' in navigator){addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));}
</script>
</body>
</html>
'''
(here.parent / 'index.html').write_text(head + body + tail)
sw = (here / 'sw.template.js').read_text().replace('__VERSION__', VERSION)
(here.parent / 'sw.js').write_text(sw)
print('built version', VERSION)
