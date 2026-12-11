import float8
class CPU:
    def __init__(self, memory, start_pc=0):
        self.memory=memory
        self.registers=([0]*16) 
        self.pc=start_pc & 0xFF
        self.ir=0
        self.step_count=0
        self.halted=False
        self.halt_reason=""
        self.last_overflow = False

    def fetch(self):
        current_pc=self.pc
        high_byte=(self.memory[self.pc])
        low_byte=(self.memory[(self.pc+1)&0xFF])
        self.ir=(high_byte << 8) | low_byte
        self.pc=(self.pc+2)&0xFF
        return current_pc
    
    def decode(self, instruction):
        opcode = (instruction >> 12) & 0xF
        r=(instruction >> 8) & 0xF
        s=(instruction >> 4) & 0xF
        t=instruction & 0xF
        xy=instruction & 0xFF
        return opcode, r, s, t, xy

    def execute(self, current_pc):
        opcode, r, s, t, xy = self.decode(self.ir)
        self.last_overflow=False
        if opcode == 0x4:
            self.registers[t] = self.registers[s]    
        elif opcode == 0x7:
            self.registers[r]=self.registers[s] | self.registers[t]
        elif opcode == 0x8:
            self.registers[r]=self.registers[s] & self.registers[t]
        elif opcode == 0x9:
            self.registers[r]=self.registers[s] ^ self.registers[t]
        elif opcode == 0xC:
            self.halted = True
            self.halt_reason = f"HALT at PC={current_pc:02X}"    
        elif opcode == 0x0:
            self.halted = True
            self.halt_reason = f"INVALID INSTRUCTION at PC={current_pc:02X}"  
        elif opcode == 0x5:
            a = self.registers[s]
            b = self.registers[t]
            result = (a+b) & 0xFF
            self.registers[r] = result
            self.last_overflow = ((a & 0x80) == (b & 0x80)) and ((result & 0x80) != (a & 0x80))
        elif opcode == 0x6:
            try:
                self.registers[r] = float8.add(self.registers[s],self.registers[t])
            except ValueError:
                self.halted = True
                self.halt_reason = f"FLOAT OVERFLOW at PC={current_pc:02X}"
        elif opcode == 0xA:
            val = self.registers[r]
            for _ in range(t % 8):
                 val = (val >> 1) | ((val & 1) << 7)
            self.registers[r] = val
        elif opcode == 0xB:
            if self.registers[r] == self.registers[0]:
                self.pc = xy 

    def step(self) :
        if self.halted:
            return
        if self.step_count >= 1000:
            self.halted = True
            self.halt_reason = "STEP LIMIT REACHED" 
            return
        current_pc = self.fetch() 
        self.step_count += 1
        self.execute(current_pc)

    def run(self) :
        while not self.halted:
            self.step()
            






                




       
    
