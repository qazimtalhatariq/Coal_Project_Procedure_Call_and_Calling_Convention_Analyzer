.global rbx_ok_0

rbx_ok_0:
    pushq   %rbp
    movq    %rsp, %rbp
    pushq   %rbx
    movq    %rdi, %rbx
    movq    %rbx, %rax
    popq    %rbx
    popq    %rbp
    ret
