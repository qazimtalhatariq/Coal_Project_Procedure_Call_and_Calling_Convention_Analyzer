.global bad_function

bad_function:
    pushq   %rbp
    movq    %rsp, %rbp
    movl    %edi, %eax
    movq    $100, %rbx
    addq    %rbx, %rax
    popq    %rbp
    ret
