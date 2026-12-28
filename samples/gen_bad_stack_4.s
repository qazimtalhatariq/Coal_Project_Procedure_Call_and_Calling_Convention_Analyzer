.global stack_bad_4

stack_bad_4:
    pushq   %rbp
    movq    %rsp, %rbp
    subq    $8, %rsp
    subq    $8, %rsp
    call    helper_4
    addq    $16, %rsp
    popq    %rbp
    movq    $0, %rax
    ret

helper_4:
    movq    $0, %rax
    ret
