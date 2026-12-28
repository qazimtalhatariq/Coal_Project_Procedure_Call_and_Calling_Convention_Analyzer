.global add_0

add_0:
    pushq   %rbp
    movq    %rsp, %rbp
    movl    %edi, %eax
    addl    %esi, %eax
    popq    %rbp
    ret
