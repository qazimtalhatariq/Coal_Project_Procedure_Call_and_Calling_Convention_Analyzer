.global args_ok_0

args_ok_0:
    pushq   %rbp
    movq    %rsp, %rbp
    addq    %rsi, %rdi
    addq    %rdx, %rdi
    addq    %rcx, %rdi
    addq    %r8,  %rdi
    addq    %r9,  %rdi
    movq    %rdi, %rax
    popq    %rbp
    ret
