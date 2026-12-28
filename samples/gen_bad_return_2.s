.global ret_bad_2

ret_bad_2:
    pushq   %rbp
    movq    %rsp, %rbp
    movl    %edi, %esi
    popq    %rbp
    ret
