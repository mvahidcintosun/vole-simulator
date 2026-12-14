import float8
import memory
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
        self.trace = []
        self.outputs = []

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
            return f"R{t:X}={self.registers[t]:02X}"   
        elif opcode == 0x7:
            self.registers[r]=self.registers[s] | self.registers[t]
            return f"R{r:X}={self.registers[r]:02X}"
        elif opcode == 0x8:
            self.registers[r]=self.registers[s] & self.registers[t]
            return f"R{r:X}={self.registers[r]:02X}"
        elif opcode == 0x9:
            self.registers[r]=self.registers[s] ^ self.registers[t]
            return f"R{r:X}={self.registers[r]:02X}"
        elif opcode == 0xC:
            self.halted = True
            self.halt_reason = f"HALT at PC={current_pc:02X}" 
            return ""   
        elif opcode == 0x0:
            self.halted = True
            self.halt_reason = f"INVALID INSTRUCTION at PC={current_pc:02X}" 
            return "INVALID INSTRUCTION" 
        elif opcode == 0x5:
            a = self.registers[s]
            b = self.registers[t]
            result = (a+b) & 0xFF
            self.registers[r] = result
            self.last_overflow = ((a & 0x80) == (b & 0x80)) and ((result & 0x80) != (a & 0x80))
            if self.last_overflow:
                return f"R{r:X}={result:02X} (OVERFLOW)"
            return f"R{r:X}={result:02X}"
        elif opcode == 0x6:
            try:
                self.registers[r] = float8.add(self.registers[s],self.registers[t])
                return f"R{r:X}={self.registers[r]:02X}"
            except ValueError:
                self.halted = True
                self.halt_reason = f"FLOAT OVERFLOW at PC={current_pc:02X}"
                return "FLOAT OVERFLOW" 
    
        elif opcode == 0xA:
            val = self.registers[r]
            for _ in range(t % 8):
                 val = (val >> 1) | ((val & 1) << 7)
            self.registers[r] = val
            return f"R{r:X}={val:02X}"
        elif opcode == 0xB:
            if self.registers[r] == self.registers[0]:
                self.pc = xy 
                return f"PC={xy:02X}"
            return "no jump"
        elif opcode == 0x1:
            memory.op_load_memory(self.registers,r,xy)
            return f"R{r:X}={self.registers[r]:02X}"
        elif opcode == 0x2:
            memory.op_load_value(self.registers,r,xy)
            return f"R{r:X}={self.registers[r]:02X}"
        elif opcode == 0x3:
            memory.op_store(self.registers,r,xy)
            return f"[{xy:02X}]={self.registers[r]:02X}"
        elif opcode == 0xD:
            memory.op_load_indirect(self.registers,r,t)
            return f"R{r:X}={self.registers[r]:02X}"
        elif opcode == 0xE:
            memory.op_store_indirect(self.registers,r,t)
            return f"[{self.registers[t]:02X}]={self.registers[r]:02X}"
        elif opcode == 0xF:
            text = memory.op_output(self.registers,r,t)
            self.outputs.append(text)
            return f"output: {text}"
        

    def step(self) :
        if self.halted:
            return
        if self.step_count >= 1000:
            self.halted = True
            self.halt_reason = "STEP LIMIT REACHED" 
            return
        current_pc = self.fetch() 
        self.step_count += 1
        inst = self.disassemble(self.ir)
        effect = self.execute(current_pc)
        line = f"  {self.step_count:4d} {current_pc:02X} {self.ir:04X} {inst:<22} {effect}".rstrip()
        self.trace.append(line)

    def run(self) :
        while not self.halted:
            self.step()

    def disassemble(self,instruction):
        opcode,r,s,t,xy = self.decode(instruction)
        if opcode == 0x1 :
            return f"LOAD R{r:X} <- [{xy:02X}]"
        elif opcode == 0x2 : 
            return f"LOAD R{r:X} <- {xy:02X}"
        elif opcode == 0x3 :
            return f"STORE [{xy:02X}] <- R{r:X}"
        elif opcode == 0X4 : 
            return f"MOVE R{t:X} <- R{s:X}"
        elif opcode == 0x5 : 
            return f"ADD R{r:X} <- R{s:X} + R{t:X}"
        elif opcode == 0x6 : 
            return f"FADD R{r:X} <- R{s:X} + R{t:X}"
        elif opcode == 0x7 : 
          return f"OR R{r:X} <- R{s:X} | R{t:X}"
        elif opcode == 0x8 :
            return f"AND R{r:X} <- R{s:X} & R{t:X}"
        elif opcode == 0X9 : 
            return f"XOR R{r:X} <- R{s:X} ^ R{t:X}"
        elif opcode == 0xA : 
            return f"ROT R{r:X} >> {t:X}"
        elif opcode == 0xB : 
            return f"JUMP {xy:02X} if R{r:X}==R0"
        elif opcode == 0xC :
            return "HALT"
        elif opcode == 0xD : 
            return f"LOAD R{r:X} <- [R{t:X}]"
        elif opcode == 0xE : 
            return f"STORE [R{t:X}] <- R{r:X}"
        elif opcode == 0xF:
            modes = {0: "hex",1:"signed",2:"char",3:"float"}
            mode = modes.get(t, "?")
            return f"OUT R{r:X} as {mode}"
        else:
            return "INVALID"
        
        
        
        

        
         

    






                




       
    
