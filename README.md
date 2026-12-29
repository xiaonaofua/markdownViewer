# MD ビューア

**日本語** | [English](README.en.md) | [简体中文](README.zh-CN.md)

Windows 用の軽量な Markdown ビューア / エディターです。`.md` ファイルをダブルクリックするだけで、整った表示で読めます。必要なときは、その場で編集して保存できます。

**[⬇ mdview.exe をダウンロード](https://github.com/xiaonaofua/markdownViewer/releases/latest/download/mdview.exe)**（Windows 10 / 11、約 0.5 MB、無料）

![スクリーンショット](docs/screenshot.png)

## 特長

- **かんたん**：exe を 1 つダウンロードしてダブルクリックするだけ
- **広告なし・無料**：ソースコードも公開しています（MIT ライセンス）
- **軽い**：exe は約 0.5 MB
- **速い**：起動から表示まで約 0.3 秒（ブラウザーがバックグラウンドで起動していない場合は約 0.7 秒。Core i5-8365U / メモリ 8 GB のノート PC で、小さなファイルを開いたときの実測値）
- **ファイルを外部に送信しない**：文書の処理はすべて自分の PC の中で行います
- 表、コードブロック、タスクリスト、ローカル画像、日本語のファイル名に対応
- 日本語（既定）、英語、中国語の画面表示。右上のメニューで切り替え

## インストール

プログラミングの知識や管理者権限は不要です。

1. [mdview.exe をダウンロード](https://github.com/xiaonaofua/markdownViewer/releases/latest/download/mdview.exe)する
2. ダウンロードした exe をダブルクリックし、確認画面で「はい」をクリックする
3. 任意の `.md` ファイルを右クリック →「プログラムから開く」→「別のプログラムを選択」→「MD ビューア」→「常に使う」を選ぶ

これで、`.md` ファイルをダブルクリックするだけで開けるようになります。ダウンロードした exe は削除してかまいません。

> **Windows の警告が表示された場合**
> この exe にはコード署名がないため、「Windows によって PC が保護されました」と表示されることがあります。このページからダウンロードしたものであれば、「詳細情報」→「実行」で続行できます。心配な場合は、[Releases](https://github.com/xiaonaofua/markdownViewer/releases) の `mdview.exe.sha256` でファイルを確認するか、ソースからビルドしてください。

**更新**：ウィンドウをすべて閉じ、新しい exe をダウンロードしてダブルクリックします。

**アンインストール**：インストールしたものと同じバージョンの exe をもう一度ダブルクリックし、「はい」をクリックします。exe が手元にない場合は、`%LOCALAPPDATA%\Programs\mdview\mdview.exe` をダブルクリックしてください。

## 動作環境

- Windows 10 / 11
- Chrome または Edge（表示に使用します。Edge は通常、Windows に付属しています）

## 操作方法

| 操作 | 方法 |
|------|------|
| プレビュー / 編集の切り替え | Ctrl+E、またはプレビューで段落をダブルクリック |
| 保存 | Ctrl+S |
| 長い行の折り返しの切り替え | Alt+Z、または右上の「折り返し」ボタン（初期設定は折り返しなし。選択は保存されます） |

ほかのプログラムがファイルを変更すると、プレビューを自動で更新します。未保存の内容がある場合は、通知だけを表示します。

## 補足

- インストールすると、サインイン時にブラウザーをバックグラウンドで起動するスタートアップ項目 `MdViewerWarm` を登録します（表示を速くするため）。アンインストール時に削除されます
- ウィンドウを閉じると本体は自動で終了します。次回を速く開くため、ブラウザーのプロセスはバックグラウンドに残ります
- ローカルサーバーは 127.0.0.1 だけで待ち受け、文書の読み書きにはランダムなトークンが必要です。Markdown に埋め込まれたスクリプトは実行されません
- 文書内で参照しているインターネット上の画像は読み込まれるため、画像のあるサーバーにはアクセスしたことが伝わります
- 設定とブラウザーのデータは `%LOCALAPPDATA%\mdview` に保存されます。アンインストール後に不要であれば削除してください
- JSON ファイルには [JSON ビューア](https://github.com/xiaonaofua/JSONViewer) をどうぞ

## 開発者向け

[Rust](https://rustup.rs/) が必要です。

```powershell
powershell -ExecutionPolicy Bypass -File release.ps1
```

ビルド、アイコンの埋め込み、`%LOCALAPPDATA%\Programs\mdview\` へのコピー、登録までを行います。ウィンドウをすべて閉じてから実行してください。`-BuildOnly` を付けるとビルドだけを行います（`cargo build --release` だけでは exe にアイコンが付きません）。

- `mdview.exe --install` / `--uninstall`：exe をコピーせず、その場所のまま登録 / 登録解除
- 環境変数 `MDVIEW_NO_BROWSER=1`：ブラウザーを開かず、トークン付きの URL だけを標準出力に表示（テスト用）
- `python tools/make_icon.py`：アイコンを再生成（Pillow が必要）

- `src/main.rs`：ローカルサーバーとインストール処理
- `app/viewer.html`：プレビュー / 編集画面
- `test/サンプル.md`：テスト用の文書

## ライセンス

[MIT](LICENSE)。サードパーティのライセンスは [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md) をご覧ください。
