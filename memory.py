memory = [0]*256
def read(address):
    return memory[address]
def write(address,value):
    memory[address]=value
def load_program(filename):
    with open(filename) as file:
        for line in file:
            print(line.strip())
load_program("test.txt")
