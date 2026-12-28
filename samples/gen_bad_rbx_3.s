.global rbx_bad_3

rbx_bad_3:
    pushq   %rbp
    movq    %rsp, %rbp
    movq    $100, %rbx
    movq    %rbx, %rax
    popq    %rbp
    ret
