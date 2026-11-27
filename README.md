# いそがい将徳 ホームページ

水色を軸に、本人紹介、政策、仕事・地域活動、記事、SNS、相談窓口をまとめた静的サイトです。

## 配信

- 配信ディレクトリ：`dist`
- ビルド：不要。HTML/CSS/JavaScriptをそのまま配信します。
- ローカル確認：`python -m http.server 3000 --directory dist`
- 開くURL：`http://localhost:3000`
- HTMLの再生成が必要な場合のみ `python build.py` を実行します。stats.jsonは変更しません。

## 外部更新データ

**data/stats.json は外部から1時間ごとに上書きされる。形式は version 1。**

- リポジトリ内の実ファイル：`dist/data/stats.json`
- 公開URL：`/data/stats.json`
- 外部（Claude）が変更するのは `dist/data/stats.json` だけです。パスと形式を固定してください。
- 読み込み：ブラウザ実行時に `fetch('/data/stats.json', { cache: 'no-store' })`。
- ページを開いたとき、表示タブに戻ったとき、表示中は5分ごとに読み直します。
- 未知の項目は無視します。空配列・欠損値・不正値・通信失敗は、空状態や「記録を準備しています」で扱います。
- 自由記述の表示には `textContent` のみを使います。JSONの文字列をHTMLとして解釈しません。
- 区民の声の個人情報除去は外部出力側で実施してください。任意テキストからの完全な匿名化をブラウザだけで保証するものではありません。表示は指定フィールドに限定しています。
- 現在のstats.jsonはユーザー指定のサンプルです。実データに切り替えるとき、トップと `/record/` のサンプル注意書きも担当者が確認して外してください。外部の毎時タスクが変更するのは引き続きJSONだけです。

## 自動公開

### Netlify（パスをそのまま使いやすい構成）

このリポジトリを接続し、本番ブランチを `main`、公開先を `dist` に設定。`netlify.toml` を同梱しており、stats.jsonのみのpushでも公開が走り、別のビルド処理は不要です。

### Vercel

Other/静的サイトとしてリポジトリを接続し、Production Branchをmainに設定。`vercel.json` に `dist` とstats.jsonのキャッシュ設定があります。

### GitHub Pages

`.github/workflows/pages.yml` はmainへのpushでdistを公開します。GitHubのSettings → PagesでSourceをGitHub Actionsに設定してください。このサイトは `/assets/` 等のルートURLを使うため、ユーザーサイト（`ユーザー名.github.io` リポジトリ）または独自ドメインで配信してください。通常の `/リポジトリ名/` 配下ではそのまま動きません。PagesのCDNはキャッシュヘッダーの個別設定ができないため、厳密なサーバー側no-storeが必要ならNetlify/Vercelを選んでください。

上記設定ファイルを同梱したことは、サービス接続や本番公開の完了を意味しません。実際のリポジトリURLと公開状態を確認してから予約タスクに渡してください。

## 記事・SNS

- 記事は個別HTMLページ。新着データは `dist/data/articles.json`。ホームと一覧は同じデータから作成しています。
- 記事更新時はbuild.pyのARTICLESと本文を編集し、`python build.py`でHTMLを再生成。stats.jsonを再生成しない設計です。
- Xの最新表示は公式の埋め込みを使用し、利用者が表示ボタンを押した場合に読み込みます。外部表示ができない場合も公式プロフィールへのリンクを使えます。
- LINE・X・YouTubeは2026年11月22日のユーザー提示URL。Instagramは過去の制作資料の記載を使用。
- 相談画面はメールアプリを開きます。サーバーへの偽の送信完了を表示しません。
- サンプルの予定・架空の成果は掲載していません。記事本文は本人確認前の原稿案として表示しています。

## デザインと参考

参考： https://kondo-daisuke.jp/ 、 https://masuda-yuji.jp/ 。情報の並べ方、大きな写真とメッセージ、取り組みと今後の政策を分ける構成を参考に、磯貝将徳用に新規制作。画像・ロゴ・文章を流用していません。画像は既存の本人写真と、このサイト用に描いたSVGイラストです。

## 確認

`node --test tests/stats.test.cjs`

`python verify.py`

## YouTube最新動画

トップページは dist/data/youtube.json を実行時に読み、最新動画を埋め込みます。GitHub Actionsがmainへのpush・手動実行・毎時17分（UTC）のスケジュールで公式フィードを確認します。予約実行はGitHub側で遅れる場合があります。APIキーは不要です。取得失敗時は最後に確認できた動画を維持します。stats.jsonは変更しません。
