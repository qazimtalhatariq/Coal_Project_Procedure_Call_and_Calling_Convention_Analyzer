.global add_3

add_3:
    pushq   %rbp
    movq    %rsp, %rbp
    movl    %edi, %eax
    addl    %esi, %eax
    popq    %rbp
    ret
