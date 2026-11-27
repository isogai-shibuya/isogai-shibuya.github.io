"""Read the official public YouTube feed without an API key."""
import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

TARGET = Path(__file__).parent / 'dist/data/youtube.json'
CHANNEL = 'https://www.youtube.com/@isogai_shibuya'

def get(url):
    request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0', 'Accept-Language': 'ja,en;q=0.8'})
    with urllib.request.urlopen(request, timeout=35) as response:
        return response.read().decode('utf-8')

def refresh():
    previous = json.loads(TARGET.read_text(encoding='utf-8')) if TARGET.exists() else {}
    channel_id = previous.get('channelId', '')
    if not re.fullmatch(r'UC[\w-]{22}', channel_id):
        html = get(CHANNEL + '/videos')
        candidates = [r'"externalId"\s*:\s*"(UC[\w-]{22})"',
                      r'<link[^>]+href="https://www.youtube.com/channel/(UC[\w-]{22})"',
                      r'channel_id=(UC[\w-]{22})']
        channel_id = next((m.group(1) for pattern in candidates if (m := re.search(pattern, html))), '')
        if not channel_id:
            raise ValueError('Official channel ID could not be resolved')
    root = ET.fromstring(get('https://www.youtube.com/feeds/videos.xml?channel_id=' + channel_id))
    ns = {'atom': 'http://www.w3.org/2005/Atom', 'yt': 'http://www.youtube.com/xml/schemas/2015'}
    entries = root.findall('atom:entry', ns)
    if not entries:
        raise ValueError('No public videos in official feed')
    latest = max(entries, key=lambda e: e.findtext('atom:published', '', ns))
    video_id = latest.findtext('yt:videoId', '', ns)
    if not re.fullmatch(r'[\w-]{11}', video_id):
        raise ValueError('Invalid video ID')
    result = {'channelId': channel_id, 'videoId': video_id,
              'title': latest.findtext('atom:title', '', ns),
              'publishedAt': latest.findtext('atom:published', '', ns)}
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('Latest official video:', json.dumps(result, ensure_ascii=False), flush=True)

if __name__ == '__main__':
    try:
        refresh()
    except Exception as error:
        if not TARGET.exists() or not json.loads(TARGET.read_text(encoding='utf-8')).get('videoId'):
            raise
        print('::warning::YouTube feed unavailable; retaining last confirmed video: ' + str(error))
