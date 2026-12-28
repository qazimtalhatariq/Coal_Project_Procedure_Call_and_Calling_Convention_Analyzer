.global stack_bad_3

stack_bad_3:
    pushq   %rbp
    movq    %rsp, %rbp
    subq    $8, %rsp
    subq    $8, %rsp
    call    helper_3
    addq    $16, %rsp
    popq    %rbp
    movq    $0, %rax
    ret

helper_3:
    movq    $0, %rax
    ret
