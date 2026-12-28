import os

SAMPLES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'samples')
os.makedirs(SAMPLES_DIR, exist_ok=True)

# ---------- TEMPLATES ----------
# Har template ek valid assembly function hai (correct ya bad)

# Correct: simple add
def correct_add(i):
    return f""".global add_{i}

add_{i}:
    pushq   %rbp
    movq    %rsp, %rbp
    movl    %edi, %eax
    addl    %esi, %eax
    popq    %rbp
    ret
"""

# Correct: use callee-saved properly
def correct_rbx(i):
    return f""".global rbx_ok_{i}

rbx_ok_{i}:
    pushq   %rbp
    movq    %rsp, %rbp
    pushq   %rbx
    movq    %rdi, %rbx
    movq    %rbx, %rax
    popq    %rbx
    popq    %rbp
    ret
"""

# Correct: 6 args
def correct_args(i):
    return f""".global args_ok_{i}

args_ok_{i}:
    pushq   %rbp
    movq    %rsp, %rbp
    addq    %rsi, %rdi
    addq    %rdx, %rdi
    addq    %rcx, %rdi
    addq    %r8,  %rdi
    addq    %r9,  %rdi
    movq    %rdi, %rax
    popq    %rbp
    ret
"""

# Bad: clobber RBX
def bad_rbx(i):
    return f""".global rbx_bad_{i}

rbx_bad_{i}:
    pushq   %rbp
    movq    %rsp, %rbp
    movq    $100, %rbx
    movq    %rbx, %rax
    popq    %rbp
    ret
"""

# Bad: clobber R12
def bad_r12(i):
    return f""".global r12_bad_{i}

r12_bad_{i}:
    pushq   %rbp
    movq    %rsp, %rbp
    movq    $50, %r12
    movq    %r12, %rax
    popq    %rbp
    ret
"""

# Bad: RBP pushed but not popped
def bad_rbp(i):
    return f""".global rbp_bad_{i}

rbp_bad_{i}:
    pushq   %rbp
    movq    %rsp, %rbp
    movl    %edi, %eax
    ret
"""

# Bad: stack misalignment before CALL
def bad_stack(i):
    return f""".global stack_bad_{i}

stack_bad_{i}:
    pushq   %rbp
    movq    %rsp, %rbp
    subq    $8, %rsp
    subq    $8, %rsp
    call    helper_{i}
    addq    $16, %rsp
    popq    %rbp
    movq    $0, %rax
    ret

helper_{i}:
    movq    $0, %rax
    ret
"""

# Bad: no return value in RAX
def bad_return(i):
    return f""".global ret_bad_{i}

ret_bad_{i}:
    pushq   %rbp
    movq    %rsp, %rbp
    movl    %edi, %esi
    popq    %rbp
    ret
"""

# ---------- Generate ----------
templates = {
    'correct_add': (correct_add, 6),
    'correct_rbx': (correct_rbx, 5),
    'correct_args': (correct_args, 5),
    'bad_rbx': (bad_rbx, 6),
    'bad_r12': (bad_r12, 5),
    'bad_rbp': (bad_rbp, 5),
    'bad_stack': (bad_stack, 5),
    'bad_return': (bad_return, 5),
}

count = 0
for name, (func, n) in templates.items():
    for i in range(n):
        code = func(i)
        fname = os.path.join(SAMPLES_DIR, f"gen_{name}_{i}.s")
        with open(fname, "w") as f:
            f.write(code)
        count += 1

print(f"Generated {count} sample files in {SAMPLES_DIR}")
