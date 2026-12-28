.global add_4

add_4:
    pushq   %rbp
    movq    %rsp, %rbp
    movl    %edi, %eax
    addl    %esi, %eax
    popq    %rbp
    ret
