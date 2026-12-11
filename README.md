# MD 预览器（Rust 版）

[md-viewer](../md-viewer)（Python 版）的 Rust 重写。双击 `.md` 文件，直接以**预览**方式打开；需要时切换到编辑并保存。

- 单个 `mdview.exe`，界面文件（viewer.html、marked.js、css）已编译进 exe，不依赖 Python
- 用 Chrome（或 Edge）的应用窗口显示，支持表格、代码块、任务列表、本地图片、中文文件名
- 关闭窗口后后台程序自动退出

## 编译

```bash
cargo build --release
# 生成 target/release/mdview.exe
```

## 安装

1. 把 `mdview.exe` 放到固定位置（注册时会记下它的路径）
2. 双击 `install.bat`（或运行 `mdview.exe --install`），注册打开方式，仅当前用户
3. 右键任意 `.md` → 打开方式 → 选择其他应用 → 选“MD 预览器” → 点“始终”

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
