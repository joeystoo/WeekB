from device import Node
class DeviceReg:
    def __init__ (self):
        self.deviceRegistry = {}
        
    # ESSENTIAL FUNCTIONS
    def ipObj(self, IP):
        return self.deviceRegistry[IP]
    
    def register(self, object, IP):
        self.deviceRegistry[IP] = object
    
    def getValues(self):
        return self.deviceRegistry
    
    def newDevice(self, IP, MAC, deviceType):
        return Node(IP, MAC, self, deviceType)
    
    def addPort(self, IP, name):
        self.ipObj(IP).addPort(name)
    
    def connect(self, IP1, port1, IP2, port2):
        self.ipObj(IP1).connect(port1, self.ipObj(IP2), port2)
    
    def disconnect(self, IP1, port1, IP2, port2):
        self.ipObj(IP1).disconnect(port1, self.ipObj(IP2), port2)
    
    def sendIP(self, IP, port, frame):
        self.ipObj(IP).send(port, frame)