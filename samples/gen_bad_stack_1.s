.global stack_bad_1

stack_bad_1:
    pushq   %rbp
    movq    %rsp, %rbp
    subq    $8, %rsp
    subq    $8, %rsp
    call    helper_1
    addq    $16, %rsp
    popq    %rbp
    movq    $0, %rax
    ret

helper_1:
    movq    $0, %rax
    ret
