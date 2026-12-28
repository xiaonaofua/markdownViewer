# MD ビューア

Windows 用の軽量な Markdown ビューア / エディターです。Rust で書かれています。`.md` ファイルをダブルクリックすると**プレビュー**で開き、必要なときに編集へ切り替えて保存できます。

![スクリーンショット](docs/screenshot.png)

中文说明：[README.zh-CN.md](README.zh-CN.md)

## 特長

- 単一の `mdview.exe` で動作。画面のファイル（viewer.html、marked.js、css）は exe に組み込み済みで、Python は不要
- Chrome（または Edge）のアプリウィンドウに表示。表、コードブロック、タスクリスト、ローカル画像、日本語や中国語のファイル名に対応
- 画面表示は日本語（既定）、英語、中国語に対応。右上のメニューで切り替えると、次回以降も同じ言語で表示（`%LOCALAPPDATA%\mdview\lang.txt` に保存）
- ウィンドウを閉じると本体は自動で終了（次回を速く開くため、ブラウザーのプロセスはバックグラウンドに残ります）

## 動作環境

- Windows 10 / 11
- Chrome または Edge
- ソースからビルドする場合は [Rust](https://rustup.rs/)

## ビルドとインストール

インストールすると、現在のユーザーのレジストリに次の 2 つを登録します。管理者権限は不要で、アンインストール時に削除されます。

- `.md` / `.markdown` を開くプログラムの候補
- スタートアップ項目 `MdViewerWarm`（ウィンドウを速く表示するため、ブラウザーをバックグラウンドで起動しておきます）

MD ビューアのウィンドウをすべて閉じてから実行してください。開いたままだと exe が使用中になり、上書きできません。

```powershell
powershell -ExecutionPolicy Bypass -File release.ps1
```

ビルド、`app/mdview.ico` の exe への埋め込み、`%LOCALAPPDATA%\Programs\mdview\` へのコピー、開くプログラムと .md ファイルのアイコンの登録、エクスプローラーの表示更新までを行います。

初回のみ、既定のアプリを手動で設定してください。任意の `.md` を右クリック →「プログラムから開く」→「別のプログラムを選択」→「MD ビューア」→「常に使う」を選びます（表示される名前は、インストール時の画面の言語によって変わります）。

ビルドだけを行う場合は `-BuildOnly` を付けると、`target\release\mdview.exe` が生成されます。`cargo build --release` を直接実行して作った exe にはアイコンが付きません。`install.bat`（`mdview.exe --install`）を使うと、開くプログラムの登録だけを行えます。

### アンインストール

`uninstall.bat` をダブルクリックします（または `mdview.exe --uninstall` を実行します）。

## 操作方法

| 操作 | 方法 |
|------|------|
| プレビュー / 編集の切り替え（表示位置を保ち、カーソルは読んでいた段落に移動） | Ctrl+E、またはプレビューで段落をダブルクリック |
| 保存 | Ctrl+S |

ほかのプログラムがファイルを変更すると、プレビューを自動で更新します。未保存の内容がある場合は、通知だけを表示します。

## ファイル構成

- `src/main.rs` — ローカルサーバー（127.0.0.1 のランダムなポートとランダムなトークンを使用。読み取れるのは md ファイルのあるフォルダー内のファイルのみ）
- `app/viewer.html` — プレビュー / 編集画面
- `app/marked.min.js`（MIT）、`app/github-markdown-light.css`（MIT、ライトテーマのみ）
- `test/サンプル.md` — テスト用の文書

## アイコン

`python tools/make_icon.py` で `app/mdview.ico` を再生成できます（Pillow が必要）。プレビュー画像 `app/mdview-preview.png` も同時に出力します。

## セキュリティ

- ローカルサーバーは 127.0.0.1 だけで待ち受け、文書の読み書きにはランダムなトークンが必要です
- コンテンツセキュリティポリシー（CSP）により、Markdown に埋め込まれたスクリプトの実行を禁止しています
- 文書内で参照しているインターネット上の画像は通常どおり読み込まれるため、画像のあるサーバーにはアクセスしたことが伝わります

## テスト

環境変数 `MDVIEW_NO_BROWSER=1` を設定すると、ブラウザーを開かずに、トークン付きの URL だけを標準出力に表示します。curl などで API をテストできます。

```bash
MDVIEW_NO_BROWSER=1 ./target/release/mdview.exe test/サンプル.md
```

## ライセンス

[MIT](LICENSE)。サードパーティのコンポーネントについては [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md) をご覧ください。
