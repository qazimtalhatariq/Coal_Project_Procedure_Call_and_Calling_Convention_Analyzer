.global rbp_bad_1

rbp_bad_1:
    pushq   %rbp
    movq    %rsp, %rbp
    movl    %edi, %eax
    ret
