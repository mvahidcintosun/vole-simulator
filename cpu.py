class CPU:
    def __init__(self, memory, start_pc=0):
        self.memory=memory
        self.registers=([0]*16) 
        self.pc=start_pc & 0xFF
        self.ir=0
        self.step_count=0
        self.halted=False
        self.halt_reason=""
