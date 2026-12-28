; ============================================================
; check_abi.asm - Core ABI Analysis Module (x86-64 NASM)
; System V AMD64 ABI Compliance Checker
; ============================================================

global check_stack_alignment
global check_callee_saved
global get_rsp

section .text

; ------------------------------------------------------------
; uint64_t get_rsp(void)
; Returns current RSP value
; ------------------------------------------------------------
get_rsp:
    mov rax, rsp
    ret

; ------------------------------------------------------------
; int check_stack_alignment(uint64_t rsp_value)
; Input:  RDI = RSP value to check
; Output: RAX = 1 if aligned (16-byte), 0 if misaligned
; ------------------------------------------------------------
check_stack_alignment:
    mov rax, rdi        ; RDI -> RAX
    and rax, 15         ; RAX = RSP & 0xF (mod 16)
    cmp rax, 0          ; aligned if result == 0
    sete al             ; AL = 1 if equal, else 0
    movzx rax, al       ; zero-extend AL to RAX
    ret

; ------------------------------------------------------------
; int check_callee_saved(uint64_t saved_mask, uint64_t used_mask)
; Input:  RDI = bitmask of callee-saved registers that were SAVED
;         RSI = bitmask of callee-saved registers that were USED
; Output: RAX = 1 if all used registers are saved, 0 if clobber
; ------------------------------------------------------------
check_callee_saved:
    mov rax, rdi        ; saved mask -> RAX
    and rax, rsi        ; RAX = saved & used (overlap)
    cmp rax, rsi        ; if overlap == used, all used are saved
    sete al
    movzx rax, al
    ret
