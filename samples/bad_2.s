.global misaligned_call

misaligned_call:
    pushq   %rbp            # offset = 8
    movq    %rsp, %rbp
    subq    $8, %rsp        # offset = 16
    subq    $8, %rsp        # offset = 24 (misaligned!)
    call    helper_func     # ❌ 24 % 16 = 8 ≠ 0 → misaligned!
    addq    $16, %rsp
    popq    %rbp
    movq    $0, %rax
    ret

helper_func:
    movq    $0, %rax
    ret
