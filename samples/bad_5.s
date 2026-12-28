.global bad_return

bad_return:
    pushq   %rbp
    movq    %rsp, %rbp
    movl    %edi, %ebx      # ❌ result EBX mein rakha (RAX mein hona chahiye)
    movq    %rbx, %rax
    popq    %rbp
    ret
