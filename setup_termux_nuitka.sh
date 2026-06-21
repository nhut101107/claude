#!/data/data/com.termux/files/usr/bin/bash
# setup_termux_nuitka.sh
# Cài Nuitka (Python -> native binary compiler) trên Termux/Android, aarch64.
# Đây là cơ chế bảo vệ free mạnh hơn PyArmor free, vì không còn bytecode
# Python — bản build ra là binary máy thật, phải RE binary mới đọc được logic.
#
# Chạy: bash setup_termux_nuitka.sh

set -e

echo "[1/3] Cài các package hệ thống Nuitka cần trên Android..."
pkg update -y
pkg install -y python clang patchelf ccache binutils ldd termux-elf-cleaner

echo "[2/3] Cài Nuitka + thư viện hỗ trợ build..."
pip install --upgrade pip
pip install -U Nuitka ordered-set zstandard

echo "[3/3] Kiểm tra Nuitka..."
python -m nuitka --version || {
    echo "[Lỗi] Nuitka chưa chạy được, kiểm tra lại log cài đặt phía trên."
    exit 1
}

echo
echo "Xong. Dùng 'python protect_tool_nuitka.py' để build file .py thành binary."
echo "Lưu ý: lần build đầu sẽ chậm vì phải compile C, các lần sau nhanh hơn nhờ ccache."
