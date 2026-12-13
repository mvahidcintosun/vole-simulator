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
print(machine.halt_reason)
