.global rbp_bad_2

rbp_bad_2:
    pushq   %rbp
    movq    %rsp, %rbp
    movl    %edi, %eax
    ret
