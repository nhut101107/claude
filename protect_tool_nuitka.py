#!/usr/bin/env python3
"""
protect_tool_nuitka.py
-----------------------
Compile file .py thành binary máy thật bằng Nuitka (chạy trên Termux/Android).

Khác với obfuscator (PyArmor free, hay crypter tự chế): Nuitka KHÔNG để lại
bytecode Python nào. Toàn bộ logic được dịch sang C rồi compile ra máy thật.
Muốn đọc lại logic, đối phương phải reverse-engineer file binary (disassembler,
Ghidra/IDA...) — khó hơn hẳn so với việc dịch ngược bytecode .pyc.

Cách dùng:
    python protect_tool_nuitka.py

Yêu cầu: đã chạy setup_termux_nuitka.sh trước.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path


def check_nuitka_installed() -> bool:
    result = subprocess.run(
        [sys.executable, "-m", "nuitka", "--version"],
        capture_output=True, text=True,
    )
    return result.returncode == 0


def compile_file(src_path: str, out_dir: str = "protected") -> int:
    src = Path(src_path).expanduser()

    if not src.exists():
        print(f"[Lỗi] Không tìm thấy file: {src}")
        return 1

    if src.suffix != ".py":
        print(f"[Lỗi] File phải có đuôi .py, nhận được: {src.suffix}")
        return 1

    Path(out_dir).mkdir(parents=True, exist_ok=True)

    cmd = [
        sys.executable, "-m", "nuitka",
        "--standalone",
        f"--output-dir={out_dir}",
        str(src),
    ]
    print(f"[+] Đang compile (có thể mất vài phút lần đầu): {' '.join(cmd)}")

    result = subprocess.run(cmd)

    if result.returncode != 0:
        print("[Lỗi] Nuitka build thất bại, xem log phía trên.")
        print("      Một số lỗi thường gặp trên Termux: thiếu clang/patchelf")
        print("      -> chạy lại setup_termux_nuitka.sh để kiểm tra.")
        return result.returncode

    build_dir = Path(out_dir) / f"{src.stem}.dist"
    binary_path = build_dir / src.stem

    print()
    if binary_path.exists():
        print(f"[OK] Binary đã build xong: {binary_path.resolve()}")
        print(f"     Toàn bộ thư mục cần mang theo khi chạy ở máy khác: {build_dir.resolve()}")
        print(f"     Chạy thử: ./{binary_path}")
    else:
        print(f"[OK] Build xong, kiểm tra trong: {build_dir.resolve()}")

    return 0


def main():
    print("=== Tool compile Python -> binary bằng Nuitka (bảo vệ source) ===")

    if not check_nuitka_installed():
        print("[Cảnh báo] Chưa thấy Nuitka hoạt động.")
        print("Chạy setup_termux_nuitka.sh trước.")
        print()

    try:
        src_path = input("Nhập đường dẫn file .py cần bảo vệ: ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\nĐã hủy.")
        sys.exit(1)

    if not src_path:
        print("[Lỗi] Bạn chưa nhập tên file.")
        sys.exit(1)

    out_dir = input("Thư mục xuất kết quả (Enter để dùng 'protected'): ").strip() or "protected"

    exit_code = compile_file(src_path, out_dir)
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
