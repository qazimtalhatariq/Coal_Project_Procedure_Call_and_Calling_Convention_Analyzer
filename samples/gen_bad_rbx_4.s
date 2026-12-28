.global rbx_bad_4

rbx_bad_4:
    pushq   %rbp
    movq    %rsp, %rbp
    movq    $100, %rbx
    movq    %rbx, %rax
    popq    %rbp
    ret
