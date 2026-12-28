import sys
sys.path.insert(0, 'src')
from parser import parse_assembly

import glob

for file in sorted(glob.glob("samples/*.s")):
    print(f"\n{'='*50}")
    print(f"FILE: {file}")
    print('='*50)
    funcs = parse_assembly(file)
    for name, instrs in funcs.items():
        print(f"\n  Function: {name} ({len(instrs)} instructions)")
        for instr in instrs:
            print(f"    {instr}")
