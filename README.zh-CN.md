# MD 预览器

[日本語](README.md) | [English](README.en.md) | **简体中文**

Windows 上的轻量 Markdown 预览 / 编辑工具。双击 `.md` 文件就能看到排版好的内容，需要时可以直接编辑并保存。

**[⬇ 下载 mdview.exe](https://github.com/xiaonaofua/markdownViewer/releases/latest/download/mdview.exe)**（Windows 10 / 11，约 0.5 MB，免费）

![截图](docs/screenshot.png)

## 特色

- **简单**：只需下载一个 exe 并双击
- **免费、没有广告**：源码公开（MIT 许可证）
- **轻量**：exe 约 0.5 MB
- **打开快**：从启动到显示约 0.3 秒；浏览器没有在后台运行时约 0.7 秒（在 Core i5-8365U、8 GB 内存的笔记本上打开小文件的实测值）
- **不上传文件**：文档只在本机处理
- 支持表格、代码块、任务列表、本地图片、中文文件名
- 界面支持日文（默认）、英文和中文

## 安装

不需要会编程，也不需要管理员权限。

1. [下载 mdview.exe](https://github.com/xiaonaofua/markdownViewer/releases/latest/download/mdview.exe)
2. 双击下载的 exe，在提示中点“是”
3. 右键任意 `.md` 文件 → 打开方式 → 选择其他应用 → 选“MD ビューア” → 点“始终”

之后双击 `.md` 文件就能打开，下载的 exe 可以删除。界面默认日文，可在右上角切换为中文。

> **如果出现 Windows 警告**
> exe 没有代码签名，可能会显示“Windows 已保护你的电脑”。确认是从本页面下载的，就可以点“更多信息”→“仍要运行”。不放心的话，可以用 [Releases](https://github.com/xiaonaofua/markdownViewer/releases) 里的 `mdview.exe.sha256` 核对文件，或自行从源码编译。

**更新**：关闭所有窗口，下载新的 exe 并双击。

**卸载**：再次双击与已安装版本相同的 exe，点“是”。手边没有 exe 时，双击 `%LOCALAPPDATA%\Programs\mdview\mdview.exe`。

## 系统要求

- Windows 10 / 11
- Chrome 或 Edge，用来显示窗口（Windows 通常自带 Edge）

## 使用

| 操作 | 方法 |
|------|------|
| 切换预览 / 编辑 | Ctrl+E，或在预览中双击某段 |
| 保存 | Ctrl+S |
| 切换长行自动换行 | Alt+Z，或右上角“自动换行”按钮（默认不换行，选择会被记住） |

文件被其它程序修改后，预览会自动刷新；有未保存的内容时只提示。

## 说明

- 安装时会添加开机启动项 `MdViewerWarm`，登录后在后台启动浏览器，让文件打开更快。卸载时会移除
- 关闭窗口后程序自动退出，浏览器进程会留在后台，让下次打开更快
- 本地服务只监听 127.0.0.1，读写文档需要随机令牌。Markdown 里夹带的脚本不会执行
- 文档中引用的网络图片会正常加载，图片所在的服务器能看到你的访问
- 设置和浏览器数据保存在 `%LOCALAPPDATA%\mdview`，卸载后不需要的话可以删除
- JSON 文件可以用 [JSON 预览器](https://github.com/xiaonaofua/JSONViewer)

## 开发者

需要 [Rust](https://rustup.rs/)。

```powershell
powershell -ExecutionPolicy Bypass -File release.ps1
```

依次编译、嵌入图标、复制到 `%LOCALAPPDATA%\Programs\mdview\` 并注册。运行前先关闭所有窗口。加 `-BuildOnly` 则只编译（只用 `cargo build --release` 生成的 exe 没有图标）。

- `mdview.exe --install` / `--uninstall`：不复制 exe，就地注册 / 取消注册
- 环境变量 `MDVIEW_NO_BROWSER=1`：不打开浏览器，只输出带令牌的地址（测试用）
- `python tools/make_icon.py`：重新生成图标（需要 Pillow）

- `src/main.rs`：本地服务和安装处理
- `app/viewer.html`：预览 / 编辑画面
- `test/サンプル.md`：测试用文档

## 许可证

[MIT](LICENSE)。第三方组件见 [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)。
