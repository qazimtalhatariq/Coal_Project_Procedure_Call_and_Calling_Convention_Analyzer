#!/bin/bash
# ============================================================
# AI-Based Assembly Calling-Convention Analyzer - DEMO SCRIPT
# ============================================================

set -e  # koi command fail ho toh ruk jao

echo "=================================================================="
echo "  AI-BASED ASSEMBLY CALLING-CONVENTION ANALYZER - DEMO"
echo "=================================================================="
echo ""

# 1. Environment check
echo "[1/6] Environment check..."
which python3 && python3 --version
which nasm && nasm --version
which gcc && gcc --version | head -1
echo ""

# 2. Assembly core build
echo "[2/6] Building Assembly core (NASM)..."
nasm -f elf64 src/check_abi.asm -o src/check_abi.o
gcc -shared -fPIC -o src/libabi.so src/wrapper.c src/check_abi.o
echo "  libabi.so built successfully."
echo ""

# 3. Python - Assembly integration test
echo "[3/6] Testing Python <-> Assembly integration..."
python3 src/test_abi_python.py
echo ""

# 4. Train AI model
echo "[4/6] Training AI model (Decision Tree)..."
cd ai
python3 train_model.py
cd ..
echo ""

# 5. Analyze samples
echo "[5/6] Analyzing sample files..."
echo "  --- correct_1.s ---"
python3 src/analyzer.py samples/correct_1.s
echo "  --- bad_1.s ---"
python3 src/analyzer.py samples/bad_1.s
echo "  --- bad_2.s ---"
python3 src/analyzer.py samples/bad_2.s
echo ""

# 6. Generate reports
echo "[6/6] Generating reports..."
python3 src/report.py samples/bad_1.s
python3 src/report.py samples/bad_2.s
python3 src/report.py samples/correct_1.s
echo ""

echo "=================================================================="
echo "  DEMO COMPLETE"
echo "  Reports saved in: reports/"
echo "=================================================================="
