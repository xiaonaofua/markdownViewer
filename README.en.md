# MD Viewer

[日本語](README.md) | **English** | [简体中文](README.zh-CN.md)

A lightweight Markdown viewer and editor for Windows. Double-click a `.md` file to read it nicely formatted, and edit and save it in place when you need to.

**[⬇ Download mdview.exe](https://github.com/xiaonaofua/markdownViewer/releases/latest/download/mdview.exe)** (Windows 10 / 11, about 0.5 MB, free)

![Screenshot](docs/screenshot.png)

## Features

- **Simple**: download one exe and double-click it
- **Free, no ads**: open source under the MIT license
- **Small**: the exe is about 0.5 MB
- **Fast**: about 0.3 seconds from launch to display, or about 0.7 seconds if the browser is not already running in the background (measured with a small file on a Core i5-8365U laptop with 8 GB RAM)
- **Your files stay on your PC**: documents are processed locally and never uploaded
- Supports tables, code blocks, task lists and local images
- Interface in Japanese (default), English and Chinese

## Install

No programming knowledge or administrator rights needed.

1. [Download mdview.exe](https://github.com/xiaonaofua/markdownViewer/releases/latest/download/mdview.exe)
2. Double-click the downloaded exe and click **Yes**
3. Right-click any `.md` file, choose **Open with** > **Choose another app**, select **MD ビューア** and click **Always**

From then on, double-clicking a `.md` file opens it. You can delete the downloaded exe.

The interface is Japanese by default. Use the menu at the top right to switch to English. The app is registered as "MD ビューア", its Japanese name.

> **If Windows shows a warning**
> The exe is not code-signed, so you may see "Windows protected your PC". If you downloaded it from this page, choose **More info** > **Run anyway**. To be sure, check the file against `mdview.exe.sha256` in [Releases](https://github.com/xiaonaofua/markdownViewer/releases), or build it from source.

**Update**: close all windows, then download the new exe and double-click it.

**Uninstall**: double-click an exe of the version you installed and click **Yes**. If you no longer have it, double-click `%LOCALAPPDATA%\Programs\mdview\mdview.exe`.

## Requirements

- Windows 10 / 11
- Chrome or Edge, used to display the window (Edge normally comes with Windows)

## Usage

| Action | How |
|--------|-----|
| Switch between preview and edit | Ctrl+E, or double-click a paragraph in the preview |
| Save | Ctrl+S |
| Toggle wrapping of long lines | Alt+Z, or the "Wrap" button at the top right (off by default; your choice is remembered) |

The preview refreshes automatically when another program changes the file. If you have unsaved changes, it only shows a notice.

## Notes

- Installing adds a startup item, `MdViewerWarm`, which starts the browser in the background when you sign in so that files open faster. Uninstalling removes it
- The app exits when you close the window. The browser process stays in the background to make the next launch faster
- The local server listens on 127.0.0.1 only, and reading or writing the document requires a random token. Scripts embedded in Markdown are not executed
- Images on the internet referenced by a document are loaded, so the server hosting them can see the request
- Settings and browser data are stored in `%LOCALAPPDATA%\mdview`. Delete that folder after uninstalling if you no longer need it
- For JSON files, see [JSON Viewer](https://github.com/xiaonaofua/JSONViewer)

## For developers

Requires [Rust](https://rustup.rs/).

```powershell
powershell -ExecutionPolicy Bypass -File release.ps1
```

This builds the exe, embeds the icon, copies it to `%LOCALAPPDATA%\Programs\mdview\` and registers it. Close all windows first. Add `-BuildOnly` to build without installing (`cargo build --release` alone produces an exe without an icon).

- `mdview.exe --install` / `--uninstall`: register or unregister the exe where it is, without copying it
- `MDVIEW_NO_BROWSER=1` (environment variable): print the URL with its token instead of opening a browser, for testing
- `python tools/make_icon.py`: regenerate the icon (requires Pillow)

- `src/main.rs`: local server and installer
- `app/viewer.html`: preview and edit screen
- `test/サンプル.md`: sample document for testing

## License

[MIT](LICENSE). See [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md) for third-party licenses.
