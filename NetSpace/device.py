from port import Port
from helper import *
from user import User
from hub import Hub
from switch import Switch
import random
class Node:
    def __init__(self, IP, MAC, registeryObj, deviceType):
        self.ports = {}
        self.IP = IP
        self.MAC = MAC
        self.deviceType = deviceType
        self.incoming = []
        self.queue = []
        registeryObj.register(self, IP)
        self.userBehav = User(self)
        self.hubBehav = Hub(self)
        self.switchBehav = Switch(self)
    
    def addPort(self, name):
        self.ports[name] = Port(self, name)
    
    def connect(self, startName, device, endName):
        start = self.ports.get(startName)
        end = device.ports.get(endName)
        if start is None or end is None:
            print("Error: Port not found")
            return
        start.link(end)
        end.link(start)
    
    def disconnect(self, startName, device, endName):
        start = self.ports.get(startName)
        end = device.ports.get(endName)
        if start is None or end is None:
            print("Error: Port not found")
            return
        start.link(None)
        end.link(None)
    
    def send(self, name, frame):
        port = self.ports.get(name)
        if port is None:
            print("Error: Port not found")
            return
        if port.linkTo is None:
            print("Error: Port not connected")
            return
        port.linkTo.parent.incoming.append((port.linkTo.name, frame))

    def process(self, gameLog):
        if self.deviceType == 0:
            self.userBehav.behaviour(gameLog, self.queue)
        if self.deviceType == 1:
            self.hubBehav.behaviour(gameLog, self.queue)
        if self.deviceType == 2:
            self.switchBehav.behaviour(gameLog, self.queue)