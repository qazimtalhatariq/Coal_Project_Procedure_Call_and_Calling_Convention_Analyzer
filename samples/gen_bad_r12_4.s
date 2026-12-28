.global r12_bad_4

r12_bad_4:
    pushq   %rbp
    movq    %rsp, %rbp
    movq    $50, %r12
    movq    %r12, %rax
    popq    %rbp
    ret
