.global args_ok_4

args_ok_4:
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
