.global ret_bad_1

ret_bad_1:
    pushq   %rbp
    movq    %rsp, %rbp
    movl    %edi, %esi
    popq    %rbp
    ret
