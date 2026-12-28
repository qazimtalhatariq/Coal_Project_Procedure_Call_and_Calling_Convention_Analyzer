import re
from parser import parse_assembly, get_registers, get_opcode, CALLEE_SAVED
from rules import normalize_reg

def extract_features(instructions):
    """
    Ek function ke instructions se AI features nikaalo.
    Returns: dict of features
    """
    features = {
        'num_instructions': len(instructions),
        'num_push': 0,
        'num_pop': 0,
        'num_calls': 0,
        'num_mov': 0,
        'num_arithmetic': 0,
        'callee_saved_used': 0,
        'callee_saved_saved': 0,
        'arg_regs_used': 0,
        'uses_rax': 0,
        'stack_adjust_total': 0,
        'rbp_balanced': 0,
    }

    saved_regs = set()
    rbp_pushed = False
    rbp_popped = False
    arg_regs = {'rdi', 'rsi', 'rdx', 'rcx', 'r8', 'r9'}

    for instr in instructions:
        op = get_opcode(instr)
        regs = [normalize_reg(r) for r in get_registers(instr)]

        if op.startswith('push'):
            features['num_push'] += 1
            if regs:
                saved_regs.add(regs[0])
                if regs[0] == 'rbp':
                    rbp_pushed = True
        elif op.startswith('pop'):
            features['num_pop'] += 1
            if regs and regs[0] == 'rbp':
                rbp_popped = True
        elif op.startswith('call'):
            features['num_calls'] += 1
        elif op.startswith('mov'):
            features['num_mov'] += 1
        elif op.startswith(('add', 'sub', 'xor', 'mul', 'div', 'neg', 'inc', 'dec')):
            features['num_arithmetic'] += 1

        # Stack adjust
        if op.startswith(('sub', 'add')) and regs and 'rsp' in regs:
            m = re.search(r'\$(\d+)', instr)
            if m:
                features['stack_adjust_total'] += int(m.group(1))

        # Callee-saved use
        for r in regs:
            if r in CALLEE_SAVED and r != 'rbp':
                features['callee_saved_used'] += 1
                if r in saved_regs:
                    features['callee_saved_saved'] += 1

        # Arg regs use
        for r in regs:
            if r in arg_regs:
                features['arg_regs_used'] += 1

        # RAX use
        if 'rax' in regs or 'eax' in regs:
            features['uses_rax'] += 1

    if rbp_pushed and rbp_popped:
        features['rbp_balanced'] = 1

    return features


def extract_all():
    """Saari sample files se features nikaalo"""
    import glob
    data = []
    for file in sorted(glob.glob("samples/*.s")):
        funcs = parse_assembly(file)
        for name, instrs in funcs.items():
            f = extract_features(instrs)
            f['function'] = name
            f['file'] = file
            data.append(f)
    return data


if __name__ == "__main__":
    data = extract_all()
    print(f"Total functions found: {len(data)}")
    for d in data:
        print(f"\n{d['function']} ({d['file']})")
        print(f"  instr={d['num_instructions']}, push={d['num_push']}, pop={d['num_pop']}, call={d['num_calls']}")
        print(f"  callee_saved_used={d['callee_saved_used']}, saved={d['callee_saved_saved']}, rbp_balanced={d['rbp_balanced']}")
