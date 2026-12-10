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
                errors.append(line_number)
                continue
            address, value=line.split(":")
            address=int(address.strip(),16)
            value=value.strip()
            if len(value)==4:
                first=value[0:2]
                second=value[2:4]
                write(address,int(first,16))   
                write(address+1,int(second,16)) 
            elif len(value)==2:
                write(address,int(value,16))    
    print(errors)    
load_program("test.txt") 
print(read(0),read(1),read(2),read(3),read(0x80))

