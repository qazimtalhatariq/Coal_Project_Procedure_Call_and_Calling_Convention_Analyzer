.global rbx_ok_4

rbx_ok_4:
    pushq   %rbp
    movq    %rsp, %rbp
    pushq   %rbx
    movq    %rdi, %rbx
    movq    %rbx, %rax
    popq    %rbx
    popq    %rbp
    ret
