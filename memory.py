memory = [0]*256
def read(address):
    return memory[address]
def write(address,value):
    memory[address]=value
def load_program(filename):
    with open(filename) as file:
        for line in file:
            address, value=line.split(":")
            address=int(address.strip(),16)
            value=value.strip()
            first=value[0:2]
            print(first,int(first,16))
            
                
load_program("test.txt") 
