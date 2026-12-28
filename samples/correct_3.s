.global six_args

six_args:
    pushq   %rbp
    movq    %rsp, %rbp
    addq    %rsi, %rdi      # RDI = RDI + RSI
    addq    %rdx, %rdi
    addq    %rcx, %rdi
    addq    %r8, %rdi
    addq    %r9, %rdi
    movq    %rdi, %rax      # return in RAX ✔
    popq    %rbp
    ret
