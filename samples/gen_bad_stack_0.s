.global stack_bad_0

stack_bad_0:
    pushq   %rbp
    movq    %rsp, %rbp
    subq    $8, %rsp
    subq    $8, %rsp
    call    helper_0
    addq    $16, %rsp
    popq    %rbp
    movq    $0, %rax
    ret

helper_0:
    movq    $0, %rax
    ret
