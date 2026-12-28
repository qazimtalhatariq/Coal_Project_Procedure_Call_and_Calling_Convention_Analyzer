.global seven_args_bad

seven_args_bad:
    pushq   %rbp
    movq    %rsp, %rbp
    movq    $10, %r12
    movq    %r12, %rax
    popq    %rbp
    ret
