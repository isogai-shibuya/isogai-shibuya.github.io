"""Confirm that Pages serves dist rather than a generated README page."""
import hashlib
import json
import os
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent / 'dist'
ORIGIN = 'https://isogai-shibuya.github.io'
revision = os.environ['GITHUB_SHA']
paths = {'/': 'index.html', '/assets/style.css': 'assets/style.css',
         '/assets/isogai-portrait.jpg': 'assets/isogai-portrait.jpg',
         '/profile/': 'profile/index.html', '/works/': 'works/index.html',
         '/assets/cleanup-working.png': 'assets/cleanup-working.png',
         '/assets/cleanup-result.png': 'assets/cleanup-result.png',
         '/assets/isogai-welcome.png': 'assets/isogai-welcome.png',
         '/data/stats.json': 'data/stats.json'}
paths['/assets/youtube.js'] = 'assets/youtube.js'
paths['/data/youtube.json'] = 'data/youtube.json'
for attempt in range(12):
    try:
        for url_path, file_path in paths.items():
            request = urllib.request.Request(ORIGIN + url_path + '?v=' + revision,
                headers={'Cache-Control': 'no-cache', 'User-Agent': 'Isogai-Pages-Verification'})
            with urllib.request.urlopen(request, timeout=25) as response:
                data = response.read()
                assert response.status == 200
            expected = (ROOT / file_path).read_bytes()
            assert hashlib.sha256(data).digest() == hashlib.sha256(expected).digest(), url_path
            if url_path == '/':
                assert 'あなたの声を、'.encode() in data
                assert b'class="hero"' in data
            if url_path == '/data/stats.json':
                assert json.loads(data)['version'] == 1
            if url_path == '/data/youtube.json':
                assert json.loads(data)['videoId']
            print('PASS public content:', url_path, flush=True)
        print('Verified live homepage, styles, photos, profile, works and stats JSON.', flush=True)
        break
    except Exception as error:
        if attempt == 11:
            raise
        print('Waiting for Pages propagation:', type(error).__name__, str(error), flush=True)
        time.sleep(10)
