import float8
memory = [0]*256
def read(address):
    return memory[address]
def write(address,value):
    memory[address]=value
def load_program(filename):
    errors=[]
    with open(filename) as file:
        for line_number, line in enumerate(file,1):
            line=line.split(";")[0].strip()
            if line=="":
                continue
            if ":" not in line:
                errors.append((line_number, f"missing ':' in '{line}'"))
                continue
            if len(line.split(":")[0].strip())!=2:
                errors.append((line_number, f"invalid hex value '{line}'"))
                continue
            address, value=line.split(":")
            try:
                address=int(address.strip(),16)
                value=value.strip()
                if len(value)!=2 and len(value)!=4 :
                    errors.append((line_number, f"invalid hex value '{line}'"))
                    continue
                if len(value)==4:
                    if address == 0xFF:
                        errors.append((line_number, f"invalid hex value '{line}'"))
                        continue
                    first=value[0:2]
                    second=value[2:4]
                    write(address,int(first,16))   
                    write(address+1,int(second,16)) 
                elif len(value)==2:
                    write(address,int(value,16))    
            except ValueError:
                errors.append((line_number, f"invalid hex value '{line}'"))
                continue
    return(errors)    
def op_load_value(registers,r,value):
    registers[r]=value
def op_store(registers,r,address):
    write(address,registers[r])
def op_load_memory(registers,r,address):
    registers[r]=read(address)
def op_load_indirect(registers,r,s):
    registers[r]=read(registers[s])
def op_store_indirect(registers,r,s):
    write(registers[s],registers[r])
def op_output(registers,r,x):
    value=registers[r]
    if x==0:
        return format(value,"02X")
    elif x==1:
        if value >= 128:
            value=value-256
        return str(value)
    elif x==2:
        return chr(value)
    elif x==3:
        isaret,us,mantis=float8.decode(value)
        result=(mantis/16)*2**us
        if isaret==1:
            result=-result
        return str(result)




