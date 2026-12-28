# AI-Based Assembly Procedure Call and Calling-Convention Analyzer

**Course:** Computer Organization & Assembly Language  
**Student:** Talha Tariq (B-30149)  
**Supervisor:** Sir Zaid Bin Javaid  
**University:** University of South Asia, Lahore

---

## Project Overview

This project analyzes x86-64 assembly code to detect procedure calls and verify
compliance with the **System V AMD64 ABI** (calling convention). It combines:

- A **deterministic rules engine** (CALL/RET, register usage, stack alignment)
- A **lightweight AI classifier** (Decision Tree) for risk prediction
- A **NASM x86-64 assembly module** for low-level alignment checks

---

## Features

1. Parses x86-64 assembly files (`objdump` / `gcc -S` style)
2. Detects CALL/RET sequences and function boundaries
3. Checks:
   - Register clobber (RBX, R12–R15 without save/restore)
   - Stack misalignment before CALL (16-byte ABI requirement)
   - RBP push/pop balance
   - Return value in RAX/EAX
4. AI classification (SAFE / RISKY) with confidence score
5. TXT + HTML report generation
6. Low-level Assembly module (`check_abi.asm`) invoked via C wrapper

---

## Folder Structure
