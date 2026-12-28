.global rbx_ok_2

rbx_ok_2:
    pushq   %rbp
    movq    %rsp, %rbp
    pushq   %rbx
    movq    %rdi, %rbx
    movq    %rbx, %rax
    popq    %rbx
    popq    %rbp
    ret
