.global rbx_bad_0

rbx_bad_0:
    pushq   %rbp
    movq    %rsp, %rbp
    movq    $100, %rbx
    movq    %rbx, %rax
    popq    %rbp
    ret
