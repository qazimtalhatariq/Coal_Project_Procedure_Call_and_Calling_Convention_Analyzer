.global r12_bad_3

r12_bad_3:
    pushq   %rbp
    movq    %rsp, %rbp
    movq    $50, %r12
    movq    %r12, %rax
    popq    %rbp
    ret
