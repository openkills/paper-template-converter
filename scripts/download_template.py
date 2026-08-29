#!/usr/bin/env python3
"""下载并解压期刊 LaTeX/Word 模板。

用法:
  python download_template.py <模板下载URL(zip/cls/dotx直链)> <目标目录>

行为:
- 下载 URL 指向的文件
- .zip 自动解压到目标目录
- .cls/.sty/.dotx/.tex 等单文件直接存入目标目录
- 列出解压结果，帮助确认模板文件
"""
import os
import re
import sys
import urllib.request
import zipfile


def download(url: str, dest: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=90) as r, open(dest, "wb") as f:
        f.write(r.read())
    return dest


def extract_and_report(archive: str, out_dir: str) -> None:
    if zipfile.is_zipfile(archive):
        with zipfile.ZipFile(archive) as z:
            z.extractall(out_dir)
        names = zipfile.ZipFile(archive).namelist()
        print(f"[解压] {len(names)} 个文件 -> {out_dir}")
        for n in names[:40]:
            print("  ", n)
    else:
        print(f"[单文件] -> {out_dir}")


def main() -> None:
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    url, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)

    name = url.split("/")[-1].split("?")[0].strip()
    if not name:
        name = "template.bin"
    dest = os.path.join(out_dir, name)
    print(f"[下载] {url}")
    download(url, dest)
    extract_and_report(dest, out_dir)
    print("[完成] 请在目标目录中确认 .cls/.sty/.dotx 与示例 .tex 文件")


if __name__ == "__main__":
    main()
