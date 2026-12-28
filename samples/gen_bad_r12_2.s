.global r12_bad_2

r12_bad_2:
    pushq   %rbp
    movq    %rsp, %rbp
    movq    $50, %r12
    movq    %r12, %rax
    popq    %rbp
    ret
