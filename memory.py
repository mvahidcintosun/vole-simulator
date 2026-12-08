memory = [0]*256
print(len(memory))
def read(address):
    return memory[address]
print(read(0))