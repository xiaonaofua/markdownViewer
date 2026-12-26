# 一键发布：编译 → 嵌入图标 → 复制到安装目录 → 注册打开方式和文件图标 → 刷新资源管理器
# 用法：powershell -ExecutionPolicy Bypass -File release.ps1 [-BuildOnly]
#   -BuildOnly：只编译并嵌入图标（输出 target\release\mdview.exe），不安装、不改注册表
param([switch]$BuildOnly)
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

$cargo = Join-Path $env:USERPROFILE ".cargo\bin\cargo.exe"
$ico = Join-Path $PSScriptRoot "app\mdview.ico"
$built = Join-Path $PSScriptRoot "target\release\mdview.exe"
$dir = Join-Path $env:LOCALAPPDATA "Programs\mdview"
$exe = Join-Path $dir "mdview.exe"

Add-Type -TypeDefinition @"
using System;
using System.IO;
using System.Runtime.InteropServices;

public static class MdIcon {
    [DllImport("kernel32.dll", CharSet = CharSet.Unicode, SetLastError = true)]
    static extern IntPtr BeginUpdateResource(string file, bool deleteExisting);
    [DllImport("kernel32.dll", SetLastError = true)]
    static extern bool UpdateResource(IntPtr h, IntPtr type, IntPtr name, ushort lang, byte[] data, uint size);
    [DllImport("kernel32.dll", SetLastError = true)]
    static extern bool EndUpdateResource(IntPtr h, bool discard);
    [DllImport("shell32.dll")]
    static extern void SHChangeNotify(int eventId, uint flags, IntPtr a, IntPtr b);

    // 把 .ico 里的每张图写成 RT_ICON，再写一个 RT_GROUP_ICON（ID 1）指向它们
    public static void Embed(string exe, string ico) {
        byte[] f = File.ReadAllBytes(ico);
        int count = BitConverter.ToUInt16(f, 4);
        IntPtr h = BeginUpdateResource(exe, false);
        if (h == IntPtr.Zero) throw new System.ComponentModel.Win32Exception();
        var grp = new MemoryStream();
        var w = new BinaryWriter(grp);
        w.Write((ushort)0); w.Write((ushort)1); w.Write((ushort)count);
        for (int i = 0; i < count; i++) {
            int e = 6 + 16 * i;
            int size = BitConverter.ToInt32(f, e + 8);
            int offset = BitConverter.ToInt32(f, e + 12);
            byte[] img = new byte[size];
            Array.Copy(f, offset, img, 0, size);
            if (!UpdateResource(h, (IntPtr)3, (IntPtr)(i + 1), 0, img, (uint)size))
                throw new System.ComponentModel.Win32Exception();
            w.Write(f, e, 12);          // 宽、高、颜色数、保留、平面数、位深、大小
            w.Write((ushort)(i + 1));   // 对应的 RT_ICON ID
        }
        byte[] g = grp.ToArray();
        if (!UpdateResource(h, (IntPtr)14, (IntPtr)1, 0, g, (uint)g.Length))
            throw new System.ComponentModel.Win32Exception();
        if (!EndUpdateResource(h, false)) throw new System.ComponentModel.Win32Exception();
    }

    // 通知资源管理器：文件关联已改变，重新取图标
    public static void Refresh() { SHChangeNotify(0x08000000, 0, IntPtr.Zero, IntPtr.Zero); }
}
"@

Write-Host "1/5 编译 Release ..."
& $cargo build --release
if ($LASTEXITCODE -ne 0) { throw "编译失败" }

Write-Host "2/5 嵌入图标 ..."
[MdIcon]::Embed($built, $ico)
if ($BuildOnly) { Write-Host "完成：$built"; exit 0 }

Write-Host "3/5 复制到 $dir ..."
New-Item -ItemType Directory -Force $dir | Out-Null
try { Copy-Item $built $exe -Force }
catch { throw "复制失败：可能有 MD 预览器窗口还开着，请关闭后重试。`n$_" }

Write-Host "4/5 注册打开方式和文件图标 ..."
$base = "HKCU:\Software\Classes\MdViewer.md"
New-Item -Force "$base\shell\open\command" | Out-Null
New-Item -Force "$base\DefaultIcon" | Out-Null
Set-ItemProperty $base "(default)" "Markdown 文档"
Set-ItemProperty "$base\shell\open" "FriendlyAppName" "MD 预览器"
Set-ItemProperty "$base\shell\open\command" "(default)" ("`"$exe`" `"%1`"")
Set-ItemProperty "$base\DefaultIcon" "(default)" "$exe,0"
foreach ($ext in ".md", ".markdown") {
    $k = "HKCU:\Software\Classes\$ext\OpenWithProgids"
    # 注意：对已存在的键用 New-Item -Force 会清空其中的值（例如其它编辑器的条目）
    if (-not (Test-Path $k)) { New-Item -Force $k | Out-Null }
    New-ItemProperty $k "MdViewer.md" -PropertyType None -Value ([byte[]]@()) -Force | Out-Null
}

# 开机预热浏览器（后台无窗口），并立刻预热一次
Set-ItemProperty "HKCU:\Software\Microsoft\Windows\CurrentVersion\Run" "MdViewerWarm" ("`"$exe`" --warm")
Start-Process $exe -ArgumentList "--warm"

Write-Host "5/5 刷新资源管理器图标 ..."
[MdIcon]::Refresh()
& "$env:SystemRoot\System32\ie4uinit.exe" -show

Write-Host "完成：$exe"
