import sys
import memory
import cpu
if len(sys.argv)<2:
    print("Usage: python vole.py program.txt [--trace][--start XY]")
    sys.exit(1)
filename=sys.argv[1]
trace="--trace" in sys.argv
start=0
if "--start" in sys.argv:
    index=sys.argv.index("--start")
    try:
        start=int(sys.argv[index+1],16)
    except(IndexError,ValueError):
        print("Invalid --start value")
        sys.exit(1)
try:
    errors=memory.load_program(filename)
except FileNotFoundError:
    print(f"File not found: {filename}")
    sys.exit(1)
if errors:
    print("LOAD ERRORS:")
    for line_number,message in errors:
        print(f"  Line {line_number}: {message}")
    print(f"{len(errors)} error(s) found. Program not run.")
    sys.exit(1)
initial=memory.memory[:]
machine=cpu.CPU(memory.memory,start)
machine.run()
print("OUTPUT:")
for text in machine.outputs:
    print(f"  {text}")
if trace:
    print("TRACE:")
    print(f" {'STEP':>4} {'PC':2} {'IR':4} {'INSTRUCTION':<22} EFFECT")
    for line in machine.trace:
        print(line)
print("FINAL STATE:")
print(f"  {machine.halt_reason} after {machine.step_count} steps") 
for first in (0,8):
    row=" "
    for i in range(first, first+8):
        row+= f" R{i:X}={machine.registers[i]:02X}"
    print(row)
changed=[]
for address in range(256):
    if memory.memory[address]!=initial[address]:
        changed.append(f"[{address:02X}]={memory.memory[address]:02X}")
if changed:
    print("  Changed memory: "+" ".join(changed))
else:
    print("  Changed memory: none")

