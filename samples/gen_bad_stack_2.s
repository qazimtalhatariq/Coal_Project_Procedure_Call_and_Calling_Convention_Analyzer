.global stack_bad_2

stack_bad_2:
    pushq   %rbp
    movq    %rsp, %rbp
    subq    $8, %rsp
    subq    $8, %rsp
    call    helper_2
    addq    $16, %rsp
    popq    %rbp
    movq    $0, %rax
    ret

helper_2:
    movq    $0, %rax
    ret
