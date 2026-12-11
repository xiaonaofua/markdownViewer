# MD 预览器（Rust 版）

[md-viewer](../md-viewer)（Python 版）的 Rust 重写。双击 `.md` 文件，直接以**预览**方式打开；需要时切换到编辑并保存。

- 单个 `mdview.exe`，界面文件（viewer.html、marked.js、css）已编译进 exe，不依赖 Python
- 用 Chrome（或 Edge）的应用窗口显示，支持表格、代码块、任务列表、本地图片、中文文件名
- 关闭窗口后后台程序自动退出

## 编译与安装（推荐）

```powershell
powershell -ExecutionPolicy Bypass -File release.ps1
```

一步完成：编译 → 把 `app/mdview.ico` 嵌入 exe → 复制到 `%LOCALAPPDATA%\Programs\mdview\` → 注册打开方式和 .md 文件图标 → 刷新资源管理器。
运行前要先关闭所有 MD 预览器窗口（否则 exe 被占用无法覆盖）。

首次使用还需手动设为默认应用：右键任意 `.md` → 打开方式 → 选择其他应用 → 选“MD 预览器” → 点“始终”。

只编译：`cargo build --release`（生成的 exe 没有图标）。也可用 `install.bat`（`mdview.exe --install`）只注册打开方式。

## 图标

`python tools/make_icon.py` 重新生成 `app/mdview.ico`（需要 Pillow），同时输出预览图 `app/mdview-preview.png`。

卸载：双击 `uninstall.bat`（或 `mdview.exe --uninstall`）。

## 使用

| 操作 | 快捷键 |
|------|--------|
| 切换 预览 / 编辑（原位切换，光标停在正在看的段落） | Ctrl+E，或在预览中双击某段 |
| 保存 | Ctrl+S |

文件被其它程序修改后，预览会自动刷新（有未保存内容时只提示）。

## 文件

- `src/main.rs` — 本地服务（127.0.0.1 随机端口 + 随机令牌，只能读取 md 所在文件夹内的文件）
- `app/viewer.html` — 预览/编辑画面（与 Python 版相同）
- `app/marked.min.js`（MIT）、`app/github-markdown-light.css`（MIT，仅亮色）
- `test/测试.md` — 测试用文档

## 测试

设置环境变量 `MDVIEW_NO_BROWSER=1` 运行时不会打开浏览器，只把带令牌的地址输出到标准输出，可以用 curl 测试接口：

```bash
MDVIEW_NO_BROWSER=1 ./target/release/mdview.exe test/测试.md
```
