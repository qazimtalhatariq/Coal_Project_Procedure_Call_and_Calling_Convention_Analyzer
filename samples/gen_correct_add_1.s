.global add_1

add_1:
    pushq   %rbp
    movq    %rsp, %rbp
    movl    %edi, %eax
    addl    %esi, %eax
    popq    %rbp
    ret
