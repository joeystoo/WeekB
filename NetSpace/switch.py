from packetManager import *
from helper import *

class Switch:
    def __init__(self, node):
        self.IP = node.IP
        self.MAC = node.MAC
        self.node = node
        self.CAMTable = {}
    
    def behaviour(self, gameLog, queue):
            while queue:
                origin, frame = queue.pop(0)
                self.CAMTable[frame.srcMAC] = origin
                if frame.destMAC == "FF:FF:FF:FF:FF:FF" or frame.destMAC not in self.CAMTable:
                    for port in self.node.ports.values():
                        if port.name != origin and port.linkTo != None:
                            port.linkTo.parent.incoming.append((port.linkTo.name, frame))
                else:
                    outName = self.CAMTable[frame.destMAC]
                    outPort = self.ports.get(outName)
                    if outPort and outPort.linkTo:
                        outPort.linkTo.parent.incoming.append((outPort.linkTo.name, frame))