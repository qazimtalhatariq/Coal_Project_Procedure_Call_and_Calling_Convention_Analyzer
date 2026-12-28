import re
import glob

# System V AMD64 ABI Rules
CALLEE_SAVED = {'rbx', 'rbp', 'r12', 'r13', 'r14', 'r15'}
ARG_REGS = ['rdi', 'rsi', 'rdx', 'rcx', 'r8', 'r9']
RETURN_REG = 'rax'

def parse_assembly(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()

    functions = {}
    current_func = None
    instructions = []

    for raw_line in lines:
        line = raw_line.split('#')[0].strip()
        if not line:
            continue

        if line.endswith(':'):
            if current_func:
                functions[current_func] = instructions
            label = line[:-1].strip()
            if not label.startswith('.'):
                current_func = label
                instructions = []
            continue

        if line.startswith('.'):
            continue

        if current_func:
            instructions.append(line)

    if current_func:
        functions[current_func] = instructions

    return functions

def get_registers(instruction):
    return re.findall(r'%([a-z0-9]+)', instruction.lower())

def get_opcode(instruction):
    parts = instruction.strip().split()
    return parts[0].lower() if parts else ''

# Test
if __name__ == "__main__":
    for file in sorted(glob.glob("samples/*.s")):
        print(f"\n{'='*50}\nFILE: {file}\n{'='*50}")
        funcs = parse_assembly(file)
        for name, instrs in funcs.items():
            print(f"\n=== Function: {name} ===")
            for instr in instrs:
                op = get_opcode(instr)
                regs = get_registers(instr)
                print(f"  {instr:30s} | op={op:8s} | regs={regs}")
