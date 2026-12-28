# MD 预览器

Windows 上的轻量 Markdown 预览 / 编辑工具，用 Rust 编写。双击 `.md` 文件，直接以**预览**方式打开；需要时切换到编辑并保存。

- 单个 `mdview.exe`，界面文件（viewer.html、marked.js、css）已编译进 exe，不依赖 Python
- 用 Chrome（或 Edge）的应用窗口显示，支持表格、代码块、任务列表、本地图片、中文文件名
- 界面默认日文，可在右上角切换为英文或中文，下次打开时沿用（保存在 `%LOCALAPPDATA%\mdview\lang.txt`）
- 关闭窗口后后台程序自动退出（浏览器进程会留在后台，让下次打开更快）

![截图](docs/screenshot.png)

## 系统要求

- Windows 10 / 11，已安装 Chrome 或 Edge
- 自行编译需要 [Rust](https://rustup.rs/)

## 编译与安装

安装会写入当前用户的注册表：`.md` / `.markdown` 的打开方式，以及一个开机启动项 `MdViewerWarm`（在后台预热浏览器，让窗口更快出现）。不需要管理员权限，卸载时会移除。

```powershell
powershell -ExecutionPolicy Bypass -File release.ps1
```

一步完成：编译 → 把 `app/mdview.ico` 嵌入 exe → 复制到 `%LOCALAPPDATA%\Programs\mdview\` → 注册打开方式和 .md 文件图标 → 刷新资源管理器。
运行前要先关闭所有 MD 预览器窗口（否则 exe 被占用无法覆盖）。

首次使用还需手动设为默认应用：右键任意 `.md` → 打开方式 → 选择其他应用 → 选“MD ビューア”（名称跟随安装时的界面语言）→ 点“始终”。

只编译、不安装：加上 `-BuildOnly` 参数，生成 `target\release\mdview.exe`；直接用 `cargo build --release` 生成的 exe 没有图标。也可用 `install.bat`（`mdview.exe --install`）只注册打开方式。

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
- `app/viewer.html` — 预览/编辑画面
- `app/marked.min.js`（MIT）、`app/github-markdown-light.css`（MIT，仅亮色）
- `test/サンプル.md` — 测试用文档

## 安全

- 本地服务只监听 127.0.0.1，读写文档的接口需要随机令牌
- 用内容安全策略（CSP）禁止执行 Markdown 里夹带的脚本
- 文档中引用的网络图片会正常加载，图片所在的服务器能看到你的访问

## 测试

设置环境变量 `MDVIEW_NO_BROWSER=1` 运行时不会打开浏览器，只把带令牌的地址输出到标准输出，可以用 curl 测试接口：

```bash
MDVIEW_NO_BROWSER=1 ./target/release/mdview.exe test/サンプル.md
```

## 许可证

[MIT](LICENSE)。第三方组件见 [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)。
