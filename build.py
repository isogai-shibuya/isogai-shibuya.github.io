from pathlib import Path
from html import escape as esc
import json

ROOT=Path(__file__).resolve().parent
D=ROOT/'dist';D.mkdir(exist_ok=True)
ORIGIN='https://isogai-shibuya.github.io'
LINE='https://lin.ee/phMvqD8'; X='https://x.com/isogai_shibuya'; IG='https://www.instagram.com/isogai_shibuya/';YT='https://www.youtube.com/@isogai_shibuya'
MAIL='isogai.shibuya2045@gmail.com'
NAV=[('渋谷への思い','/message/'),('プロフィール','/profile/'),('政策','/#policies'),('取り組み','/works/'),('記事・活動報告','/journal/'),('活動の記録','/record/')]

def art(kind):
 common='viewBox="0 0 600 340" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"'
 if kind=='living':
  inner='''<rect width="600" height="340" fill="#eaf6fd"/><circle cx="490" cy="75" r="35" fill="#f4d18b"/><path d="M0 290Q130 225 260 290T600 280V340H0Z" fill="#b7dbe9"/><rect x="78" y="140" width="140" height="150" fill="white"/><path d="m60 142 88-65 88 65" fill="#489CDB"/><rect x="135" y="213" width="35" height="77" fill="#16374c"/><rect x="98" y="166" width="29" height="30" fill="#b5def3"/><rect x="170" y="166" width="29" height="30" fill="#b5def3"/><rect x="283" y="95" width="90" height="195" fill="#75bce1"/><path d="M300 126h55m-55 34h55m-55 34h55m-55 34h55" stroke="white" stroke-width="12"/><path d="M455 284V172" stroke="#16374c" stroke-width="9"/><circle cx="454" cy="148" r="52" fill="#82bba8"/><path d="M385 293h150" stroke="#16374c" stroke-width="8"/><path d="M405 293v24m110-24v24" stroke="#16374c" stroke-width="8"/>'''
 elif kind=='connection':
  inner='''<rect width="600" height="340" fill="#eaf6fd"/><circle cx="300" cy="175" r="128" stroke="#b6dceb" stroke-width="2" stroke-dasharray="9 9"/><rect x="207" y="150" width="187" height="90" rx="45" fill="white"/><path d="M243 212h115" stroke="#489CDB" stroke-width="9"/><circle cx="170" cy="125" r="25" fill="#f2d4b8"/><path d="M131 226v-53q39-35 78 0v53" fill="#489CDB"/><circle cx="431" cy="125" r="25" fill="#f2d4b8"/><path d="M392 226v-53q39-35 78 0v53" fill="#16374c"/><circle cx="300" cy="70" r="23" fill="#f2d4b8"/><path d="M265 145v-32q35-24 70 0v32" fill="#82bba8"/><path d="M215 80h-80V35h104v35Z" fill="white"/><path d="M374 287h85v-45H349v30Z" fill="white"/><path d="M155 57h60m150 205h70" stroke="#89bdda" stroke-width="5"/>'''
 else:
  inner='''<rect width="600" height="340" fill="#eaf6fd"/><path d="M115 260h370" stroke="#bedce9" stroke-width="3"/><path d="m150 255 80-75 70 42 135-130" stroke="#489CDB" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/><path d="M388 92h47v49" stroke="#489CDB" stroke-width="12" stroke-linecap="round"/><rect x="210" y="222" width="44" height="38" fill="#9dcde3"/><rect x="280" y="210" width="44" height="50" fill="#75bce1"/><rect x="350" y="164" width="44" height="96" fill="#489CDB"/><circle cx="151" cy="156" r="23" fill="#f2d4b8"/><path d="M121 243v-48q30-27 60 0v48" fill="#16374c"/><path d="m126 239-9 43m55-43 9 43" stroke="#16374c" stroke-width="10"/><circle cx="453" cy="220" r="22" fill="#f2d4b8"/><path d="M423 290v-36q30-24 60 0v36" fill="#82bba8"/><path d="m460 65 7-18m-33 10-6-15m57 32 16-7" stroke="#b6dceb" stroke-width="5"/>'''
 return f'<svg {common}>{inner}</svg>'

def icon(kind):
 return '<svg viewBox="0 0 64 64" fill="none" aria-hidden="true"><path d="M12 18h40v30H12zM22 27h20M22 35h14" stroke="#91d5f3" stroke-width="3"/><circle cx="48" cy="46" r="10" fill="#16374c" stroke="#91d5f3" stroke-width="3"/></svg>'

def header(active=''):
 links=''.join(f'<a href="{u}"'+(' aria-current="page"' if active==t else '')+f'>{t}</a>' for t,u in NAV)
 return f'''<a class="skip" href="#main">本文へ進む</a><div class="preview-line">いそがい将徳 ホームページ · 掲載原稿確認版</div><header class="header"><a class="brand" href="/" aria-label="いそがい将徳 トップページ"><span class="brandmark" aria-hidden="true"></span><span class="brandname">いそがい将徳<small>MASANORI ISOGAI</small></span></a><button class="menubtn" aria-controls="nav" aria-expanded="false" aria-label="メニューを開く"><span></span><span></span><span></span></button><nav class="nav" id="nav" aria-label="メインメニュー">{links}<a class="navcontact" href="/contact/">ご意見・ご相談</a></nav></header>'''

def contactband():return f'''<section class="contactband"><div class="wrap"><div><span class="en">YOUR VOICE</span><h2>あなたの声を、<br>聞かせてください。</h2><p>暮らしの困りごと、地域への思い、やってみたいこと。<br>小さな気づきから、お話しできたらうれしいです。</p></div><div class="contactactions"><a class="btn" href="/contact/">ご意見・ご相談</a><a class="btn light" href="{LINE}" target="_blank" rel="noopener">公式LINEでつながる</a></div></div></section>'''
def footer():return f'''<footer class="footer"><div class="wrap"><div class="footergrid"><div class="footerbrand">いそがい将徳<small>あなたの声を、渋谷の未来に。</small><small>渋谷区政への挑戦</small></div><nav class="footerlinks" aria-label="フッターメニュー">{''.join(f'<a href="{u}">{t}</a>' for t,u in NAV)}<a href="/schedule/">活動予定</a><a href="/contact/">お問い合わせ</a><a href="/privacy/">個人情報の取り扱い</a><a href="{X}" target="_blank" rel="noopener">X</a><a href="{IG}" target="_blank" rel="noopener">Instagram</a><a href="{YT}" target="_blank" rel="noopener">YouTube</a></nav></div><div class="footbottom"><span>© 2026 Masanori Isogai</span><span>異なる声を聴き、理由を説明し、必要なら改める。</span></div></div></footer><a class="backtop" href="#top">PAGE TOP</a>'''

def page(path,title,body,description='',active='',band=True,extra=''):
 target=D/(path.strip('/')+'/index.html' if path!='/' else 'index.html');target.parent.mkdir(parents=True,exist_ok=True)
 canonical=ORIGIN+path
 title_full=(title+'｜いそがい将徳' if path!='/' else 'いそがい将徳｜あなたの声を、渋谷の未来に。')
 description=description or '渋谷区政に挑戦する、いそがい将徳（磯貝将徳）。現場の声を聞き、課題を整理し、実行できる形にします。'
 target.write_text(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title_full)}</title><meta name="description" content="{esc(description)}"><meta name="theme-color" content="#489CDB"><meta property="og:type" content="website"><meta property="og:title" content="{esc(title_full)}"><meta property="og:description" content="{esc(description)}"><meta property="og:image" content="{ORIGIN}/assets/isogai-portrait.jpg"><meta property="og:url" content="{canonical}"><link rel="canonical" href="{canonical}"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/style.css"><link rel="alternate" type="application/rss+xml" title="いそがい将徳 新着記事" href="/feed.xml">{extra}</head><body id="top">{header(active)}<main id="main">{body}</main>{contactband() if band else ''}{footer()}<script src="/assets/site.js" defer></script></body></html>''',encoding='utf-8')

def top(en,title,lead=''):
 return f'<section class="pagetop"><div class="wrap"><div class="breadcrumb"><a href="/">ホーム</a> / {esc(title)}</div><span class="en">{en}</span><h1>{title}</h1>'+ (f'<p>{lead}</p>' if lead else '')+'</div></section>'

ARTICLES=[
 {'slug':'from-cleanup-to-dialogue','category':'コラム','title':'ごみ拾いから、街の声を聞く場づくりへ。','summary':'一人で始めたごみ拾い。「拾う会議」の経験から、地域と関わる入口について考えます。','date':'2026-11-27','kind':'connection'},
 {'slug':'make-information-usable','category':'仕事と地域活動','title':'制度を「使える情報」にする。前職で取り組んだ案内サイトの改善','summary':'複雑な手続きを、迷わず使える形へ。人事部での仕事と、暮らしの情報について。','date':'2026-11-27','kind':'living'},
 {'slug':'three-pillars-for-shibuya','category':'政策への思い','title':'暮らし・関わり・挑戦。3つの「続けられる」を渋谷に。','summary':'住み続けること、地域とつながること、新しい一歩。それぞれの選択を支える街へ。','date':'2026-11-27','kind':'challenge'}]

def articlecard(a):
 return f'''<a class="articlecard" href="/journal/{a['slug']}/" data-article data-type="{a['category']}"><div class="artvisual">{art(a['kind'])}<span class="visualcaption">{a['category']}</span></div><div><span class="tag">{a['category']}</span><time datetime="{a['date']}">2026.11.27</time></div><h3>{a['title']}</h3><p>{a['summary']}</p><span class="draft">掲載原稿案</span></a>'''

POLICIES=[
 {'slug':'living','title':'暮らし続けられる渋谷','en':'LIVING','copy':'好きな渋谷に、これからも。','lead':'住まい、子育て、働き方、暑さ対策、生活情報。日々の暮らしを支え、将来も渋谷で暮らす選択ができる環境を整えます。','tags':['住まい','子育て','暑さ・歩行環境','行政情報'],'items':[
 ('住み続けるための課題を知る','住居費や住み替えなど、暮らし続けるうえで何が負担になっているのか。実際の声とデータを確認し、区としてできる支援を検討します。'),
 ('子育てと仕事を支える','子育て支援は、制度の有無に加えて、必要なときに使えることが大切です。利用する方の困りごとを聞き、情報と使いやすさを改善していきます。'),
 ('歩きやすく、ひと休みできる街へ','暑い日の通り道や、休憩できる場所など、日常の歩きやすさを見直します。現地の状況と利用する方の声から、必要な対策を考えます。'),
 ('必要な情報に迷わずたどり着けるように','行政の手続きや支援を、探しやすく、分かりやすく。前職で案内サイトを整えた経験も生かし、制度を使う側の目線で考えます。')]},
 {'slug':'connection','title':'関わり続けられる渋谷','en':'CONNECTION','copy':'自分に合う距離で、街とつながる。','lead':'町会や団体に所属していなくても、忙しくても。地域を知り、声を届け、関わりたいときに一歩を踏み出せる入口をつくります。','tags':['地域の入口','公共空間','短時間の参加','活動の負担軽減'],'items':[
 ('地域の情報と入口を分かりやすく','どこで何が行われ、どう参加できるかが分かることを大切にします。地域活動の情報や相談先を、必要な人に届ける方法を考えます。'),
 ('無理のない関わり方を増やす','短い時間、オンライン、自分の得意なこと。暮らしや仕事に合う方法で関われるようにし、参加しないという選択も尊重します。'),
 ('公共空間を使う相談をしやすく','地域の企画を実現するときの相談先や手続きを分かりやすくし、利用する人と周囲の暮らしの両方に配慮した運用を考えます。'),
 ('活動する人の負担を軽くする','地域の担い手が無理なく続けられるように。準備、調整、情報発信など、運営に関わる仕事の経験から支え方を考えます。')]},
 {'slug':'challenge','title':'挑戦し続けられる渋谷','en':'CHALLENGE','copy':'「やってみたい」が、動き出す街へ。','lead':'子ども・若者の学びから、地域活動、事業者やNPOの取り組みまで。アイデアを試し、その先も続けられる仕組みを考えます。','tags':['探究・キャリア教育','地域と企業の連携','小さく試す','継続の支援'],'items':[
 ('学びと社会をつなぐ','学校と地域・企業が関わり、子どもたちが多様な仕事や生き方に触れる機会をつくる。教育に関わる仕事の経験も生かして考えます。'),
 ('小さく試す入口をつくる','地域で新しいことを始めたい方が、相談し、実際に試せるように。安全や周囲への配慮と両立できる進め方を考えます。'),
 ('試した後の継続も考える','単発の開催で終わらず、運営や協力の体制、費用などを見通せるように。実証から次の一歩につなぐ支援を検討します。'),
 ('人や組織の強みをつなぐ','住民、学校、事業者、NPO。それぞれの得意なことや思いを聞き、協力しやすい関係づくりを進めます。')]}]

home=f'''<section class="hero"><div class="herotext"><span class="eyebrow reveal">渋谷区政への挑戦</span><span class="pill">現場の声から、実行できる形へ。</span><h1 class="reveal">あなたの声を、<br><span class="accent">渋谷の未来に。</span></h1><p class="herodesc reveal">この街で、暮らし続けたい。関わりたい。挑戦したい。<br>一人ひとりの思いを聞き、<br>実現できる方法を、一緒に考えます。</p><div class="heroaction"><a class="btn" href="#policies">政策の3本柱</a><a class="textlink" href="/message/">渋谷への思い</a></div></div><figure class="herophoto"><img src="/assets/isogai-portrait.jpg" alt="水色のネクタイ姿の磯貝将徳" width="600" height="800" fetchpriority="high"><figcaption class="heroname">いそがい<ruby>将徳<rt>まさのり</rt></ruby><small>MASANORI ISOGAI</small></figcaption></figure><span class="scrollhint">SCROLL TO EXPLORE</span></section>
<div class="introline"><div class="wrap"><p><strong>現場の声を聞き、課題を整理し、実行できる形にする。</strong><br>まちづくりの仕事と地域活動で培った経験を、渋谷へ。</p><a href="/profile/">いそがい将徳について</a></div></div>
<section class="section" id="news"><div class="wrap"><div class="sectionhead"><div><span class="en">JOURNAL & NEWS</span><h2 class="sectiontitle">いま考えていること。<br>取り組んでいること。</h2></div><a class="textlink" href="/journal/">記事一覧を見る</a></div><div class="news-grid" id="home-articles">{''.join(articlecard(a) for a in ARTICLES)}</div></div></section>
<section class="message"><div class="wrap message-grid"><div class="photo"><img src="/assets/isogai-portrait.jpg" alt="渋谷の街並みを背景に笑う磯貝将徳" width="600" height="800" loading="lazy"></div><div><span class="en">MY MESSAGE</span><h2>街の未来は、<br>暮らしの中の声から。</h2><p>渋谷で育ち、地域の活動やまちづくりの仕事に関わってきました。ごみ拾いの後に街の課題を話し合う「拾う会議」、地域で人が出会う場の運営。人の話を聞くことで、初めて見えてくる課題がありました。</p><p>大切にしたいのは、声を聞いた、その先。何を調べ、どう進め、何が難しいのかも伝えながら、暮らしをよりよくする方法を考えていきます。</p><span class="signature">いそがい将徳</span><a class="textlink" href="/message/">思いを読む</a></div></div></section>
<section class="section" id="policies"><div class="wrap"><div class="sectionhead"><div><span class="en">POLICY</span><h2 class="sectiontitle">3つの「続けられる」を、渋谷に。</h2></div></div><div class="policyrows">'''
for p in POLICIES:
 home+=f'''<article class="policyrow"><div class="policyart">{art(p['slug'])}</div><div class="policytext"><span class="en">{p['en']}</span><h3>{p['title']}</h3><p>{p['copy']}<br>{p['lead']}</p><ul>{''.join('<li>'+t+'</li>' for t in p['tags'])}</ul><a class="morelink" href="/policy/{p['slug']}/">取り組みたいことを読む</a></div></article>'''
home+=f'''</div></div></section><section class="section work"><div class="wrap"><div class="sectionhead"><div><span class="en">EXPERIENCE</span><h2 class="sectiontitle">人の思いを、形にしてきた経験。</h2><p class="sectionlead">これまでの仕事・地域活動をご紹介します。</p></div><a class="textlink" href="/works/">取り組みを詳しく見る</a></div><div class="workgrid"><article class="workitem">{icon('voice')}<h3>ごみ拾いから、<br>街を話し合う場へ。</h3><p>一人で始めた清掃活動から、ごみ拾い後に地域の課題を話す「拾う会議」の企画へ。地域と関わるきっかけをつくってきました。</p><a href="/works/#cleanup">拾う会議・清掃活動</a></article><article class="workitem">{icon('work')}<h3>複雑な手続きを、<br>使える情報に。</h3><p>前職の人事部で、労務手続きの専用案内サイトを提案。仲間と情報を整理し、公開まで進めました。</p><a href="/works/#information">前職での改善の取り組み</a></article><article class="workitem">{icon('town')}<h3>地域の企画を、<br>支える仕事。</h3><p>北渋などの地域活動や、まちづくりの仕事に関わってきました。人が集まる場を、準備と調整から支えます。</p><a href="/works/#community">地域の企画・運営</a></article></div></div></section>
<section class="section"><div class="wrap"><div class="sectionhead"><div><span class="en">ACTIVITY RECORD</span><h2 class="sectiontitle">日々の活動を、見える形に。</h2></div><a class="textlink" href="/record/">活動の記録を見る</a></div><p class="sectionlead">街頭での対話、地域で伺った声。記録を積み重ね、その後の取り組みにつなげます。</p><div class="record-summary" data-record-summary><p>記録を準備しています。</p></div><p class="site-notice">現在は連携確認用のサンプルデータを表示しています。実際の活動実績ではありません。</p></div></section>
<section class="section social" id="social"><div class="wrap"><div class="sectionhead"><div><span class="en">FOLLOW THE EVERYDAY</span><h2 class="sectiontitle">日々の発信は、SNSでも。</h2></div></div><div class="sociallinks"><a href="{X}" target="_blank" rel="noopener"><b>X</b><span>日々の活動・発信</span><small>@isogai_shibuya</small></a><a href="{IG}" target="_blank" rel="noopener"><b>Instagram</b><span>写真で見る日々の活動</span><small>@isogai_shibuya</small></a><a href="{YT}" target="_blank" rel="noopener"><b>YouTube</b><span>渋谷ほどき</span><small>@isogai_shibuya</small></a><a href="{LINE}" target="_blank" rel="noopener"><b>公式LINE</b><span>ご意見・活動案内</span><small>友だち追加</small></a></div><div class="feedarea"><div class="feedcopy"><b>Xの最新投稿</b><p>公式アカウントの投稿を、このページでも表示できます。<br>表示されない場合は、Xの公式アカウントからご覧ください。</p></div><button class="btn light" id="load-social">最新投稿を表示</button></div><div id="social-feed" hidden></div></div></section>
<section class="section"><div class="wrap schedulemini"><div><span class="en">MEET & TALK</span><h2>街で、お話ししませんか。</h2><p>街頭でのご挨拶や対話の予定は、公式LINE・Xでもお知らせします。短い一言から、お気軽にお声がけください。</p></div><div class="schedulelinks"><a href="/schedule/">活動予定・対話のご案内</a><a href="https://calendar.app.google/H8YPg8WvgafMaER69" target="_blank" rel="noopener">個別に話す時間を予約する</a><a href="{LINE}" target="_blank" rel="noopener">公式LINEで案内を受け取る</a></div></div></section><script src="/assets/stats.js" defer></script>'''
page('/','ホーム',home)

message=top('MESSAGE','あなたの声を、渋谷の未来に。','現場の声を聞き、課題を整理し、実行できる形にする。')+'''<section class="content"><div class="wrap reading"><p class="summary">渋谷で暮らす一人ひとりが、自分の望む暮らしと未来を選べるように。私は、まちづくりの仕事や地域活動で培った経験を、渋谷区政に生かしたいと考えています。</p><h2>原点は、地元でできることを探したこと。</h2><p>渋谷で育ち、学生時代には渋谷区の成人式実行委員長を務めました。就職や転勤で地元を離れた経験を通じて、渋谷への思いを改めて感じ、地域のために自分ができることを考えるようになりました。</p><p>その一つが、出勤前のごみ拾いです。活動を続ける中で地域の方々との接点が生まれ、ごみ拾い後に街の課題を話し合う「拾う会議」の企画にもつながりました。</p><h2>声を聞いた、その先を大切に。</h2><p>前職の人事部では、複雑な労務手続きを分かりやすく伝える専用サイトを提案し、仲間と公開まで進めました。地域でも職場でも、課題を整理し、使える形にすることの大切さを感じてきました。</p><p>今、まちづくりの仕事や地域の活動に関わる中でも、立場の違う人たちの思いを聞き、協力できる方法を考えることを大切にしています。その経験を、制度や地域の仕組みの改善につなげたいと思っています。</p><h2>関わり方も、幸せの形も、一人ひとり。</h2><p>地域の活動に積極的に参加する方も、仕事や家庭で忙しい方も、静かに暮らしたい方もいます。地域への参加は、一人ひとりの選択です。参加の有無にかかわらず、暮らしと安心を支えることを大切にします。</p><p>異なる声に耳を傾け、判断の理由を説明し、必要なら考えを改める。すぐに答えが出ないことも、難しいことも含めて、取り組みの経過を伝えていきます。</p><p>あなたの声を、渋谷の未来に。暮らしの中で感じる小さな困りごとから、ぜひ聞かせてください。</p><span class="signature">いそがい将徳</span></div></section>'''
page('/message/','渋谷への思い',message,active='渋谷への思い')

profile=top('PROFILE','いそがい将徳について','まちづくりの仕事と地域活動で培った経験を、渋谷へ。')+'''<section class="content"><div class="wrap"><div class="profilelayout"><img class="portrait" src="/assets/isogai-portrait.jpg" width="600" height="800" alt="磯貝将徳の顔写真"><div><span class="en">MASANORI ISOGAI</span><h2>磯貝 将徳<br><small style="font-size:16px;font-weight:500">いそがい まさのり</small></h2><p>1995年生まれ。5歳の頃から渋谷区で育つ。生命保険会社で支社業務や人事部の労務管理を経験し、その後、まちづくりの仕事へ。</p><p>地域の企画・運営や清掃活動、教育に関わる取り組みなど、さまざまな現場で人の声を聞き、関係する人たちと実行できる方法を考えてきました。</p><dl class="profiledata"><dt>生年月日</dt><dd>1995年5月18日</dd><dt>学びの場</dt><dd>渋谷同胞幼稚園、渋谷区立加計塚小学校、高輪中学校・高等学校、早稲田大学商学部</dd><dt>仕事</dt><dd>まちづくり・エリアマネジメント、教育に関わる取り組み</dd><dt>大切にすること</dt><dd>現場の声を聞き、課題を整理し、実行できる形にすること。</dd></dl><a class="textlink" href="/works/">これまでの仕事・地域活動</a></div></div><div class="reading"><h2>これまでの歩み</h2><ol class="timeline"><li><b>2015年</b><span>渋谷区の成人式実行委員長を務める。</span></li><li><b>2018年</b><span>早稲田大学商学部を卒業。日本生命保険相互会社に入社。支社業務と人事部の労務管理を経験。</span></li><li><b>2022年</b><span>清掃活動「ひとりできれいにプロジェクト」を始める。地域との共催や「拾う会議」の企画へ。</span></li><li><b>2023年</b><span>クオルエリアマネジメント株式会社に入社。地域のイベント運営や情報発信に携わる。</span></li><li><b>2024年</b><span>中高生のキャリア支援に取り組むミラッソ株式会社の設立に参画。</span></li></ol><h2>自分に見えていない不便を知る。</h2><p>利き腕を骨折したとき、普段は気にも留めなかったドアの重さや、ドアノブの形による使いにくさを感じました。同じ街でも、置かれた状況によって見える課題は違います。自分の経験だけで判断せず、困っている方の話を聞く姿勢を大切にしたいと考えています。</p></div></div></section>'''
profile=profile.replace('<div class="reading"><h2>これまでの歩み', '<figure class="welcome-photo"><img src="/assets/isogai-welcome.png" alt="水色のネクタイ姿で両手を広げる磯貝将徳" width="1536" height="1024" loading="lazy"></figure><div class="reading"><h2>これまでの歩み')
page('/profile/','プロフィール',profile,active='プロフィール')

works=top('EXPERIENCE','これまでの仕事・地域活動','地域で、職場で。人の思いを聞き、実行できる形をつくる経験を重ねてきました。')+'<section class="content"><div class="wrap">'
for id_,kind,title,paras in [
 ('cleanup','connection','ごみ拾いから、街の課題を話し合う場へ。',[('取り組み','「ひとりできれいにプロジェクト」と名付け、出勤前の清掃活動を始めました。地域との協働にも取り組み、恵比寿新聞との共催イベントや、ごみ拾い後に街の課題を話し合う「拾う会議」を企画・実施しました。'),('私が大切にしてきたこと','きれいにする活動をきっかけに、地域の方と出会い、話を聞くこと。参加する人が街のことを考え、自分にできる関わり方を見つける入口をつくることです。')]),
 ('information','living','複雑な労務手続きを、分かりやすい案内に。',[('取り組み','前職の人事部では、職制によって手続きが一部異なり、事務負担や間違いが生じやすいという課題がありました。私は専用の社内案内サイトを提案し、推進役として公開まで進めました。'),('私の担当','担当分野が異なるメンバーと、情報の形式をそろえて整理。進捗の確認やフォローを行い、予定していたスケジュールで公開しました。')]),
 ('community','challenge','地域の企画を、準備と調整から支える。',[('取り組み','北渋フェスティバルなどの地域活動や、まちづくりの仕事に関わってきました。北渋の準備資料では、ステージ構成や出演者、機材など、開催に必要な情報を整理しています。'),('区政に生かしたいこと','地域で何かを実現するとき、企画に加えて、関係者との調整や段取りが欠かせません。活動する人たちの声を聞き、無理なく続けられる方法を考える経験を、地域を支える仕組みづくりに生かしたいと考えています。')])]:
 visual = '<figure class="activity-photo"><img src="/assets/cleanup-working.png" alt="トングと袋を使ってごみを拾う磯貝将徳" width="394" height="603" loading="lazy"><figcaption>地域での清掃活動</figcaption></figure>' if id_=='cleanup' else art(kind)
 works+=f'<article class="workdetail" id="{id_}"><div class="artvisual">{visual}</div><div><h2>{title}</h2>'+''.join(f'<h3>{a}</h3><p>{b}</p>' for a,b in paras)+'</div></article>'
works+='<p class="statusnote">これまでの本人資料を基にまとめた掲載原稿案です。組織全体の成果と本人の担当範囲、写真・年月等は公開前に確認します。</p></div></section>'
page('/works/','これまでの仕事・地域活動',works,active='取り組み')

for p in POLICIES:
 body=top(p['en'],p['title'],p['copy'])+f'<section class="content"><div class="wrap"><div class="policyintro"><div class="policyart">{art(p["slug"])}</div><div><h2>{p["copy"]}</h2><p>{p["lead"]}</p></div></div><div class="policyitems">'+''.join(f'<article class="policyitem"><h3>{t}</h3><p>{text}</p></article>' for t,text in p['items'])+f'</div><div class="readmorebar"><p>暮らしの中で感じること、実際に困っていることを教えてください。</p><a class="btn" href="/contact/?theme={p["title"]}">このテーマについて声を届ける</a></div><p class="statusnote">取り組みたい方向性としての提案です。具体策は、現場の声、制度、区の権限、費用等を調査しながら検討します。</p></div></section>'
 page('/policy/'+p['slug']+'/',p['title'],body,active='政策')

journal=top('JOURNAL & NEWS','記事・活動報告','現場で聞いたこと、仕事や地域活動の経験、渋谷で取り組みたいことをお伝えします。')+'''<section class="content"><div class="wrap"><div class="filterbar" aria-label="記事の分野">'''+''.join(f'<button data-category="{c}" aria-pressed="{str(c=="すべて").lower()}">{c}</button>' for c in ['すべて','コラム','仕事と地域活動','政策への思い'])+'''</div><label for="article-search">記事をキーワードで探す</label><input class="searchfield" id="article-search" type="search" placeholder="例：ごみ拾い、手続き、地域"><p class="results-count" id="results-count" aria-live="polite">3件の記事</p><div class="news-grid">'''+''.join(articlecard(a) for a in ARTICLES)+'''</div><p id="empty-results" class="empty" hidden>当てはまる記事がありません。キーワードや分野を変えてお探しください。</p><p class="statusnote">現在の記事は、これまでの会話・本人資料に基づいて作成した掲載原稿案です。</p></div></section>'''
page('/journal/','記事・活動報告',journal,active='記事・活動報告')

cleanup=[
 ('はじめは、地元でできる小さなことから。',[
 '地域のために何かしたい。そう思ったとき、最初から大きな企画や立派な役職が必要なわけではないと思います。私にとって、その入口の一つがごみ拾いでした。出勤前のわずかな時間に、自分の暮らす街を歩き、ごみを拾う。「ひとりできれいにプロジェクト」と名付けて始めた活動です。',
 'ごみ拾いは、一人でも始められます。道具を持ち、自分が歩ける範囲で取り組むことができます。仕事や暮らしの合間にできることから始めた経験は、地域との関わりを考えるうえで、今も大切な原点です。',
 '一方で、続けるうちに、その意味は私の中で少しずつ変わっていきました。道に落ちているものに目を向けると、普段は通り過ぎていた場所の様子が見えてきます。自分が暮らす街を、少し違う目線で見るようになりました。']),
 ('街を歩くと、気づくことがある。',[
 'ごみ拾いをしていると、街の変化や、場所による違いに目が向きます。ただ、ごみが落ちているという光景だけを見て、原因や解決策を決めつけることはできません。そこを使う人、暮らす人、清掃や管理に関わる人。それぞれから見えている事情があるはずです。',
 '気づいたことを、そのまま答えにしない。なぜそうなっているのかを考え、人の話を聞き、必要に応じて制度や管理の方法を調べる。現場を歩くことと、状況を整理することは、一緒に進めていく必要があると考えています。',
 'これは清掃に限らないと思います。歩きにくい道、休みたいときに座れない場所、使い方が分かりにくい施設。暮らしの中の小さな違和感も、誰かにとっては日々の負担かもしれません。まず気づき、本人の話を聞くことから始めたいと思っています。']),
 ('一人の活動が、地域との接点に。',[
 '活動では、地域との協働も大切にしてきました。恵比寿新聞と共催で、ごみ拾いのイベントを開催した経験があります。また、ごみ拾い活動をテーマに「渋谷のラジオ」に出演する機会もいただきました。',
 '一人で取り組むことと、誰かと一緒に取り組むことには、それぞれの良さがあります。一人なら、自分の生活に合う時間に始められる。一緒に取り組めば、自分だけでは気づかなかったことに触れる機会が生まれます。',
 '大切なのは、どちらか一つの関わり方を正解にしないことだと感じています。定期的に参加できる人もいれば、一度だけなら参加できる人もいます。仕事や家庭の事情によって、関わり方が変わることもあります。その違いを尊重できる入口を考えたいと思います。']),
 ('ごみ拾いの後に、街のことを話し合う。',[
 'こうした活動の中で、ごみ拾いの後に街の課題について話し合う「拾う会議」を企画・実施しました。活動をして終わりにするのではなく、そこで気づいたことや、普段の暮らしで感じていることを話す機会をつくる取り組みです。',
 '街について意見を持っていても、改まった会議で話すのは難しいと感じることがあります。まず一緒に何かをして、その後に話す。その順番なら話しやすいこともあるのではないかと考えました。地域と関わるきっかけに、いくつもの形があってよいと思います。',
 'もちろん、意見を集めるだけで課題が解決するわけではありません。何が共通しているのか、意見が分かれるのはどこか、事実として確認すべきことは何か。その後の整理や調査が必要です。話す場をつくることと、話されたことを次につなげること。その両方を大切にしたいと考えています。']),
 ('「参加できる人」だけで街を考えない。',[
 '地域の活動を大切にしたいと思う一方で、活動に参加していない人の声にも目を向ける必要があります。忙しくて時間が取れない、体調や移動に制約がある、どこに行けばよいか分からない。参加しない理由も、参加したい度合いも、人によって違います。',
 '地域との関わりは、一人ひとりの選択です。参加することを求めるために、つながりを増やしたいのではありません。必要なときに情報が届くこと。困ったときに相談できること。何かやってみたいと思ったときに入口が分かること。そのような選択肢を増やしたいと思っています。',
 '街頭での短い一言、オンラインでの意見、日々の暮らしの中での相談。声の届け方も一つに限る必要はありません。参加の形や声の大きさだけで判断せず、そこにどんな事情があるのかを聞く姿勢を持ちたいと考えています。']),
 ('声を聞いた後、どう進めるか。',[
 'ごみ拾いや地域の企画に関わってきた経験から、現場に足を運ぶこと、人の話を聞くことの大切さを感じています。同時に、何を調べ、誰と相談し、どのような方法が使えるかを整理していく仕事も欠かせないと考えています。',
 '一つの要望に対しても、すぐにできること、関係者の調整が必要なこと、制度や費用を確認しなければならないことがあります。望まれる方法をそのまま実行できないときにも、何が課題で、ほかにどのような方法があるのかを考え、説明することが必要です。',
 '私が大切にしたいのは、現場の声を聞き、課題を整理し、実行できる形にすることです。声を聞いたことだけで終わらず、その後の調査や取り組みの経過も伝える。簡単に答えが出ないことも含めて、一緒に考えていきたいと思っています。']),
 ('あなたの声を、渋谷の未来に。',[
 '一人で始めたごみ拾いから、地域との共催、街の課題を話す場づくりへ。これまでの経験を、地域への入口や、声を届ける仕組みを考えることに生かしたいと思っています。',
 '暮らし続けられる。関わり続けられる。挑戦し続けられる渋谷。そのために必要なことは、暮らす一人ひとりの経験の中にもあるはずです。自分の見えている範囲だけで決めず、皆さんの声を聞きながら、取り組みを進めたいと考えています。',
 '日常の中で気になったことや、やってみたいと思っていることがあれば、ぜひ聞かせてください。短い一言からで構いません。あなたの声を、渋谷の未来に。その言葉を、日々の行動と説明につなげていきます。'])]
information=[('分かりにくさも、負担になる。',['前職の人事部では、担当する職制の労務管理に携わっていました。手作業による負担があり、ほかの職制の手続きを基本にしながら、一部だけ異なる部分もありました。似ているけれど同じではない。そうした違いが、間違いにつながりやすい状況でした。','制度や手続きには、それぞれ理由があります。ただ、それを使う側にとっては、必要な情報に迷わずたどり着けることが大切です。情報が存在していても、探しにくかったり、違いが分かりにくかったりすれば、利用する人にも、案内する人にも負担がかかります。']),('専用の案内サイトを提案。',['そこで私は、労務領域のさまざまな手続きについて形式をそろえ、専用の社内案内サイトをつくることを提案しました。自ら推進役となり、担当分野の異なるメンバーと整理を進めました。','通常の業務を抱えながら進めるため、進捗を確認し、必要に応じてフォローすることも大切でした。定例会議で確認を重ね、予定していたスケジュールで公開することができました。']),('形にするには、仲間との調整が必要。',['この経験で大切だったのは、サイトをつくるという発想だけではありません。必要な情報を知っている人と確認し、形式をそろえ、公開までの段取りを進めること。その過程があって、実際に使える形になります。','この取り組みについて、どれだけミスや作業時間が減ったかという数値を示せるわけではありません。私が担当したこと、実際に進めたことを、正確に伝えることも大切にしたいと思っています。']),('暮らしの制度にも、使う人の目線を。',['暮らしの支援や行政の手続きでも、似た課題はないでしょうか。対象になる制度があっても、知らなければ使えません。案内にたどり着いても、自分が対象か、何を準備するかが分からなければ、途中で諦めてしまうこともあるかもしれません。','だからこそ、現場で何が分かりにくいのかを聞き、案内や手続きの改善につなげることが必要だと考えています。制度をつくることと、必要な人が使えるようにすること。その両方を、暮らしの目線から考えたいと思っています。'])]
pillars=[('暮らし続けられる。',['住まい、子育て、働き方、暑さや歩行環境。渋谷の暮らしには、一人ひとり違う困りごとがあります。好きな街でこれからも暮らしたいと思ったとき、その選択を支えるために何が必要か。現場の声と状況を調べることから考えます。','必要な支援を使いやすくすること、暮らしに関する情報を分かりやすく届けることも、その一つです。生活の負担や不便を、具体的な改善につなげたいと考えています。']),('関わり続けられる。',['地域の活動に関心があっても、最初の接点が分からないことがあります。定期的な参加が難しい人もいます。関わりたいと思ったときに、自分の生活に合う方法を見つけられる入口をつくりたいと思っています。','同時に、地域の活動を支えている方の負担にも目を向けます。企画や運営の現場で感じたことを生かし、活動する人にも、これから関わる人にも使いやすい仕組みを考えます。']),('挑戦し続けられる。',['子どもや若者が社会や仕事に触れ、自分の未来を考える機会。地域で新しい企画を試したい人の相談先。挑戦にも、さまざまな形があります。','一度試せることに加えて、その後も続けられるかが大切です。関係する人の協力、費用、場所、手続きなどを考え、次の一歩につながる方法を検討していきます。']),('三つの柱を、現場の声から具体的に。',['三つの柱は、別々のものではないと思います。安心して暮らせることが、地域と関わる余裕や、新しいことを試す土台になることもあります。人とのつながりから、暮らしの困りごとへの手がかりが生まれることもあります。','具体策は、声を聞き、制度や費用を調べ、関係する人と考えながら深めます。参加や挑戦を望むかどうかも、一人ひとりの選択です。それぞれの思いが尊重される渋谷を目指します。'])]

for a,sections in zip(ARTICLES,[cleanup,information,pillars]):
 toc='<div class="toc"><b>この記事の内容</b><ol>'+''.join(f'<li><a href="#section-{i}">{title}</a></li>' for i,(title,_) in enumerate(sections,1))+'</ol></div>'
 body=top('JOURNAL',a['title'])+f'<article class="content"><div class="wrap reading"><div class="articlemeta"><span class="tag">{a["category"]}</span><time class="date" datetime="2026-11-27">原稿作成：2026.11.27</time><span class="site-notice">公開前の掲載原稿案</span></div><p class="summary">{a["summary"]}</p>'+toc
 if a['slug']=='from-cleanup-to-dialogue':body+='<figure class="article-photo"><img src="/assets/cleanup-result.png" alt="清掃活動で集めたごみの袋を持つ磯貝将徳" width="583" height="567" loading="lazy"><figcaption>ひとりできれいにプロジェクトでの清掃活動</figcaption></figure>'
 for i,(title,paras) in enumerate(sections,1):body+=f'<section><h2 id="section-{i}">{title}</h2>'+''.join('<p>'+p+'</p>' for p in paras)+'</section>'
 body+=f'<div class="articlefooter"><p class="small">文：磯貝将徳のこれまでの本人資料・会話を基に作成した原稿案。掲載前に本人が内容を確認します。活動の新たな開催や成果を報告する記事ではありません。</p><button class="btn light" data-copy-url>この記事のURLをコピー</button><div class="article-related"><h3>あわせて読む</h3>'+''.join(f'<a href="/journal/{b["slug"]}/">{b["title"]}</a>' for b in ARTICLES if b!=a)+f'</div><a class="btn" href="/contact/">ご意見を届ける</a></div></div></article>'
 page('/journal/'+a['slug']+'/',a['title'],body,a['summary'],active='記事・活動報告')

contact=top('CONTACT','ご意見・ご相談','暮らしの困りごとや、街への思いを聞かせてください。')+f'''<section class="content"><div class="wrap contactlayout"><div><h2>話しやすい方法で、<br>お声がけください。</h2><p>地域のこと、暮らしのこと、政策へのご意見。まずは内容を伺い、調べたり相談したりしながら、できることを考えます。</p><a class="btn line" href="{LINE}" target="_blank" rel="noopener">公式LINEで相談する</a><p><a href="mailto:{MAIL}">{MAIL}</a></p><a class="textlink" href="https://calendar.app.google/H8YPg8WvgafMaER69" target="_blank" rel="noopener">個別に話す時間を予約する</a><p class="statusnote">個人の住所・電話番号、第三者の氏名など、詳しい個人情報は最初のメッセージには書かず、必要に応じて確認させてください。返信にお時間をいただく場合があります。</p></div><form class="contactform" id="contact-form"><label for="contact-theme">ご相談のテーマ</label><select id="contact-theme"><option>全般・その他</option>{''.join('<option>'+p['title']+'</option>' for p in POLICIES)}</select><label for="contact-name">お名前（任意）</label><input id="contact-name" autocomplete="name" maxlength="80"><label for="contact-email">返信先メールアドレス（任意）</label><input id="contact-email" type="email" autocomplete="email" maxlength="254"><label for="contact-message">ご意見・ご相談</label><textarea id="contact-message" required maxlength="3000" placeholder="日々の暮らしで気になっていることなど"></textarea><p class="small">ボタンを押すと、お使いのメールアプリに内容を引き継ぎます。サイトから直接送信・保存はしません。内容を確認して、メールアプリで送信してください。</p><button class="btn" type="submit">メールを作成する</button><p class="small" id="contact-status" aria-live="polite"></p><a class="site-notice" href="/privacy/">個人情報の取り扱い</a></form></div></section>'''
page('/contact/','ご意見・ご相談',contact,band=False)

schedule=top('MEET & TALK','活動予定・対話のご案内','街頭でのご挨拶、個別の対話など、お会いできる機会をご案内します。')+f'''<section class="content"><div class="wrap reading"><h2>最新の街頭予定</h2><p>現在、ホームページの予定欄を準備しています。実施が確定した街頭予定は、公式LINEとXでお知らせします。</p><p><a class="btn line" href="{LINE}" target="_blank" rel="noopener">公式LINEで案内を受け取る</a> <a class="btn light" href="{X}" target="_blank" rel="noopener">Xで最新の案内を見る</a></p><p class="small">※天候や現地の状況により、時間・場所を変更または中止する場合があります。</p><h2>個別にお話しする</h2><p>まとまった時間で話したい方は、予約ページから空き時間をご確認ください。</p><a class="btn" href="https://calendar.app.google/H8YPg8WvgafMaER69" target="_blank" rel="noopener">対話の時間を予約する</a><h2>活動の記録</h2><p>街頭や地域での対話について、回数や時間、伺った声を記録していきます。</p><a class="textlink" href="/record/">活動の記録を見る</a></div></section>'''
page('/schedule/','活動予定',schedule)

privacy=top('PRIVACY','個人情報の取り扱い')+f'''<section class="content"><div class="wrap reading"><p>ご意見や相談をお寄せいただく際の情報の取り扱いについてご案内します。</p><h2>ご連絡いただいた情報について</h2><p>メールや公式LINEでいただいた内容は、ご相談への対応や連絡、活動や政策の検討のために使用します。相談内容やお名前など、個人を特定できる情報を、ご本人の同意なくホームページで公開しません。</p><h2>お問い合わせ画面について</h2><p>このサイトのお問い合わせ画面は、入力内容をお使いのメールアプリへ引き継ぐ方式です。この画面からサーバーへ入力内容を送信したり、サイト内に保存したりすることはありません。メールアプリ上で送信する前に内容をご確認ください。</p><h2>活動の記録について</h2><p>活動の記録では、公開用に整理した件数や、個人を特定できる情報を含まない地域の声を掲載します。現在は連携確認用のサンプルを表示しており、実際の活動実績ではありません。</p><h2>外部サービスについて</h2><p>SNS、予約ページ、LINE等へ移動した場合は、それぞれのサービスの方針が適用されます。Xの投稿表示は「最新投稿を表示」を押した場合に読み込みます。文字はお使いの端末のフォントで表示します。</p><h2>お問い合わせ先</h2><p><a href="mailto:{MAIL}">{MAIL}</a></p><p class="small">掲載原稿確認版。正式公開前に、実際の受付・運用方法と一致しているか確認します。</p></div></section>'''
page('/privacy/','個人情報の取り扱い',privacy,band=False)

record=top('ACTIVITY RECORD','活動の記録','街頭での対話と、地域で伺った声を記録します。')+'''<section class="content"><div class="wrap"><p class="sample-banner">連携確認用のサンプル表示です。以下の数字・区民の声は実際の活動実績ではありません。</p><p id="stats-updated" class="stats-updated" aria-live="polite">記録を読み込んでいます。</p><div id="stats-error" class="empty" hidden><p>記録を準備しています。しばらくしてから、もう一度ご覧ください。</p><button class="btn light" id="stats-retry">もう一度読み込む</button></div><div id="stats-content" hidden><div id="stats-metrics" class="stats-metrics"></div><section class="record-section"><div class="sectionhead"><div><span class="en">WEEKLY ACTIVITY</span><h2 class="sectiontitle">週ごとの街頭活動</h2></div><label class="chart-select">表示する記録<select id="stats-chart-mode"><option value="sessions">回数</option><option value="hours">時間</option></select></label></div><div id="stats-weekly" class="stats-weekly"></div></section><div class="record-tables"><section class="record-section"><h2>よく立つ場所</h2><div id="stats-places"></div></section><section class="record-section"><h2>町丁ごとの訪問記録</h2><div id="stats-chome"></div></section></div><section class="record-section"><span class="en">VOICES FROM SHIBUYA</span><h2 class="sectiontitle">地域で伺った声</h2><p id="stats-voice-total" class="stats-updated"></p><div id="stats-category-counts" class="stats-category-counts"></div><label for="stats-category">分野で絞り込む</label><select id="stats-category" class="stats-filter"><option value="">すべての分野</option></select><p id="stats-voice-count" class="stats-updated" aria-live="polite"></p><div id="stats-voices" class="stats-voices"></div></section></div></div></section><script src="/assets/stats.js" defer></script>'''
page('/record/','活動の記録',record,active='活動の記録')
(D/'assets'/'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#16374c"/><path d="M19 14v35h30" stroke="#69b8df" stroke-width="8" fill="none"/><circle cx="45" cy="18" r="7" fill="white"/></svg>',encoding='utf-8')
(D/'data').mkdir(exist_ok=True)
(D/'data'/'articles.json').write_text(json.dumps(ARTICLES,ensure_ascii=False,indent=2),encoding='utf-8')
urls=['/','/message/','/profile/','/works/','/journal/','/record/','/schedule/','/contact/','/privacy/']+['/policy/'+p['slug']+'/' for p in POLICIES]+['/journal/'+a['slug']+'/' for a in ARTICLES]
(D/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+ORIGIN+u+'</loc></url>' for u in urls)+'</urlset>',encoding='utf-8')
(D/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+ORIGIN+'/sitemap.xml\n',encoding='utf-8')
(D/'feed.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>いそがい将徳 記事・活動報告</title><link>'+ORIGIN+'</link><description>渋谷の暮らしと地域の取り組み</description>'+''.join('<item><title>'+esc(a['title'])+'</title><link>'+ORIGIN+'/journal/'+a['slug']+'/</link><guid>'+ORIGIN+'/journal/'+a['slug']+'/</guid><description>'+esc(a['summary'])+'</description></item>' for a in ARTICLES)+'</channel></rss>',encoding='utf-8')
print('Generated',len(urls),'pages; main article characters:',sum(len(p) for _,paras in cleanup for p in paras))
