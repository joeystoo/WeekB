from packetManager import *
from helper import *

class Router:
    def __init__(self, node):
        self.IP = node.IP
        self.MAC = node.MAC
        self.ARPTable = {}
        self.node = node


    def behaviour(self, gameLog, queue):
        while queue:
            origin, frame = queue.pop(0)
            
            

