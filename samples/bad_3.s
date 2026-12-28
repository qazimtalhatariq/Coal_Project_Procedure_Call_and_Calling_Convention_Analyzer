.global bad_rbp

bad_rbp:
    pushq   %rbp            # push kiya
    movq    %rsp, %rbp
    movl    %edi, %eax
    ret                     # ❌ popq %rbp bhool gaya!
