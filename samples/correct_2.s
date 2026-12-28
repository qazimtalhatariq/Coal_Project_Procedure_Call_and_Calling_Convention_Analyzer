.global good_with_rbx

good_with_rbx:
    pushq   %rbp
    movq    %rsp, %rbp
    pushq   %rbx            # RBX save kiya ✔
    movq    %rdi, %rbx
    movq    %rbx, %rax
    popq    %rbx            # RBX restore kiya ✔
    popq    %rbp
    ret
