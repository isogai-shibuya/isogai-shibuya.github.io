(() => {
  'use strict';
  const section = document.getElementById('latest-youtube');
  if (!section) return;
  const player = section.querySelector('[data-youtube-player]');
  const title = section.querySelector('[data-youtube-title]');
  const link = section.querySelector('[data-youtube-link]');
  fetch('/data/youtube.json', { cache: 'no-store', signal: AbortSignal.timeout(12000) })
    .then(response => { if (!response.ok) throw new Error('unavailable'); return response.json(); })
    .then(data => {
      if (!/^[A-Za-z0-9_-]{11}$/.test(data.videoId)) throw new Error('invalid video');
      const frame = document.createElement('iframe');
      frame.src = 'https://www.youtube-nocookie.com/embed/' + data.videoId + '?rel=0';
      frame.title = typeof data.title === 'string' ? data.title : '磯貝将徳の最新動画';
      frame.loading = 'lazy';
      frame.referrerPolicy = 'strict-origin-when-cross-origin';
      frame.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
      frame.allowFullscreen = true;
      player.replaceChildren(frame);
      title.textContent = frame.title;
      link.href = 'https://www.youtube.com/watch?v=' + data.videoId;
      link.textContent = 'この動画をYouTubeで見る';
    })
    .catch(() => {
      player.textContent = '動画は公式YouTubeからもご覧いただけます。';
      title.textContent = '渋谷の話題や日々の活動を、動画でお届けします。';
    });
})();
