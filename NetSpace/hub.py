from packetManager import *
from helper import *

class Hub:
    def __init__(self, node):
        self.IP = node.IP
        self.MAC = node.MAC
        self.node = node

    def behaviour(self, gameLog, queue):
        while queue:
            origin, frame = queue.pop(0)
            for portName, port in self.node.ports.items():
                if portName != origin and port.linkTo != None:
                    port.linkTo.parent.incoming.append((port.linkTo.name, frame))