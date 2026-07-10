class Gate:
    def __init__(self, truthTable):
        self.portLib = {}
        self.truthTable = truthTable
    
    def addConnection(self, name, port):
        self.portLib[name] = port
    
    def process(self):
        self.truthTable.process(self.portLib)

    def printState(self, name):
        print('incoming: ' + self.portLib[name].incoming)
        print('current: ' + self.portLib[name].current)

    def changeState(self, name, state):
        self.portLib[name].incoming = state


class Port:
    def __init__(self):
        self.incoming = '0'
        self.current = '0'
    
    def cycle(self):
        self.current = self.incoming
        self.incoming = '0'
        

class TruthTable:
    def __init__(self, dictionary, inNames, outNames):
        self.dictionary = dictionary
        self.inNames = inNames
        self.outNames = outNames


    def process(self, portLib):

        for i in self.outNames:
            portLib[i].cycle()

        inputs = []
        outputs = []
        for i in self.inNames:
            inputs.append(portLib[i])

        for i in self.outNames:
            outputs.append(portLib[i])

        values = ''
        for i in inputs:
            values += i.current

        result = self.dictionary[values]

        for i in range(len(outputs)):
            outputs[i].incoming = result[i]


        

AND = {
    '00': '0',
    '10': '0',
    '01': '0',
    '11': '1'
}

OR = {
    '00': '0',
    '10': '1',
    '01': '1',
    '11': '1'
}

NOT = {
    '0': '1',
    '1': '0'
}

NAND = {
    '00': '1',
    '10': '1',
    '01': '1',
    '11': '0'
}

NOR = {
    '00': '1',
    '10': '0',
    '01': '0',
    '11': '0'
}

DIODE = {
    '0': '0',
    '1': '1'
}

XOR = {
    '00': '0',
    '10': '1',
    '01': '1',
    '11': '0'
}

XNOR = {
    '00': '1',
    '10': '0',
    '01': '0',
    '11': '1'
}

ON = {
    '0': '1',
    '1': '1'
}

OFF = {
    '0': '0',
    '1': '0'
}

MUX = {
#    S = selector D = data
#    SD
    '00': '00',
    '10': '00',
    '01': '10',
    '11': '01'
}

DLATCH = {
# W = write D = data M = memory (use memory port value as memory) O = out
#    MWD    MO
    '000': '00',
    '001': '00',
    '010': '00',
    '011': '11',
    '100': '11',
    '101': '11',
    '110': '00',
    '111': '11'
}

DECODER = {
    '000': '00000001',
    '001': '00000010',
    '010': '00000100',
    '011': '00001000',
    '100': '00010000',
    '101': '00100000',
    '110': '01000000',
    '111': '10000000'
}




def connect(nodes, names):
    for i in range(len(nodes)):
        nodes[i].addConnection(names[i], Port())


gate = Gate(TruthTable(DLATCH, ['feedback', 'write', 'data'], ['feedback', 'out']))

connect([gate], ['feedback'])
connect([gate], ['write'])
connect([gate], ['data'])
connect([gate], ['out'])

def tick():
    gate.process()
while True:
    tick()
    gate.changeState('write', input())
    gate.changeState('data', input())
    print('---')
    gate.printState('feedback')
    print('---')