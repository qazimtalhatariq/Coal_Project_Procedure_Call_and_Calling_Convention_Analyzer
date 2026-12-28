.global rbx_bad_5

rbx_bad_5:
    pushq   %rbp
    movq    %rsp, %rbp
    movq    $100, %rbx
    movq    %rbx, %rax
    popq    %rbp
    ret
