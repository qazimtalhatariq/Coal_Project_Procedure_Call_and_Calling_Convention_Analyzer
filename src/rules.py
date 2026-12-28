import re
import glob
from parser import parse_assembly, get_registers, get_opcode, CALLEE_SAVED

def normalize_reg(reg):
    mapping = {
        'eax': 'rax', 'ebx': 'rbx', 'ecx': 'rcx', 'edx': 'rdx',
        'esi': 'rsi', 'edi': 'rdi', 'ebp': 'rbp', 'esp': 'rsp',
        'r8d': 'r8', 'r9d': 'r9', 'r10d': 'r10', 'r11d': 'r11',
        'r12d': 'r12', 'r13d': 'r13', 'r14d': 'r14', 'r15d': 'r15'
    }
    return mapping.get(reg, reg)

def analyze_function(name, instructions):
    violations = []
    saved_regs = set()
    rbp_pushed = False
    rbp_popped = False
    stack_offset = 0
    uses_rax_as_return = False

    for i, instr in enumerate(instructions, 1):
        op = get_opcode(instr)
        raw_regs = get_registers(instr)
        regs = [normalize_reg(r) for r in raw_regs]

        if op.startswith('push'):
            if regs:
                saved_regs.add(regs[0])
                if regs[0] == 'rbp':
                    rbp_pushed = True
                stack_offset += 8
        elif op.startswith('pop'):
            if regs:
                if regs[0] == 'rbp':
                    rbp_popped = True
                stack_offset -= 8

        if op.startswith('sub') and regs and 'rsp' in regs:
            m = re.search(r'\$(\d+)', instr)
            if m:
                stack_offset += int(m.group(1))
        elif op.startswith('add') and regs and 'rsp' in regs:
            m = re.search(r'\$(\d+)', instr)
            if m:
                stack_offset -= int(m.group(1))

        if op.startswith('call'):
            if stack_offset % 16 != 0:
                violations.append(
                    f"Line {i}: Stack not 16-byte aligned before CALL "
                    f"(offset={stack_offset}) [Stack Misalignment]"
                )

        if op.startswith('mov') and regs:
            dest = regs[-1]
            if dest in CALLEE_SAVED and dest not in saved_regs and dest != 'rbp':
                violations.append(
                    f"Line {i}: {dest.upper()} (callee-saved) used without save "
                    f"[Register Clobber]"
                )

        if op.startswith('mov') and regs and regs[-1] in ('rax', 'eax'):
            uses_rax_as_return = True
        if op.startswith('add') and regs and regs[-1] in ('rax', 'eax'):
            uses_rax_as_return = True
        if op.startswith('xor') and regs and regs[0] in ('rax', 'eax'):
            uses_rax_as_return = True

    if rbp_pushed and not rbp_popped:
        violations.append("RBP pushed but never popped [Stack Corruption]")

    if instructions and not uses_rax_as_return:
        violations.append("Return value not placed in RAX/EAX [ABI Return Violation]")

    return violations


def analyze_file(filename):
    funcs = parse_assembly(filename)
    return {name: analyze_function(name, instrs) for name, instrs in funcs.items()}

if __name__ == "__main__":
    for file in sorted(glob.glob("samples/*.s")):
        print(f"\n{'='*55}\nFILE: {file}\n{'='*55}")
        results = analyze_file(file)
        for func, viols in results.items():
            print(f"\nFunction: {func}")
            if viols:
                print("  STATUS: VIOLATIONS FOUND")
                for v in viols:
                    print(f"    - {v}")
            else:
                print("  STATUS: ABI COMPLIANT")
