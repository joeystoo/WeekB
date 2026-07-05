from packetManager import *
import random
from helper import *

class User:
    def __init__(self, node):
        self.IP = node.IP
        self.MAC = node.MAC
        self.node = node
        self.ARPTable = {}
        self.ARPWait = []

    
    def behaviour(self, gameLog, queue):
        while queue:
            origin, frame = queue.pop(0)
            if frame.etherType == "0x0800":
                packet = frame.payload
                log(f"Device {self.IP} received IP packet from {packet.src}: {packet.content}", gameLog)
            elif frame.etherType == "0x0806":
                ARP = frame.payload
                if ARP.op == 1:
                    self.ARPTable[ARP.senderIP] = ARP.senderMAC
                    if ARP.targetIP == self.IP:
                        packet = ARPPacket(2, self.MAC, self.IP, ARP.senderMAC, ARP.senderIP)
                        sendFrame = Frame(self.MAC, ARP.senderMAC, "0x0806", packet)
                        self.node.send(origin, sendFrame)
                elif ARP.op == 2:
                    self.ARPTable[ARP.senderIP] = ARP.senderMAC
        
        randomIP = random.randint(1234, 1235)
        if randomIP != self.IP:
            if randomIP not in self.ARPTable:
                sendingPacket = IPPacket(self.IP, randomIP, "helllo!")
                sendingFrame = Frame(self.MAC, "FF:FF:FF:FF:FF:FF" , "0x0800", sendingPacket)
                self.ARPWait.append(sendingFrame)
                ARPreq = ARPPacket(1, self.MAC, self.IP, None, randomIP)
                ARP = Frame(self.MAC, "FF:FF:FF:FF:FF:FF" , "0x0806", ARPreq)
                for port in self.node.ports.values():
                    self.node.send(port.name, ARP)
            else:
                sendingPacket = IPPacket(self.IP, randomIP, "helllo!")
                destMAC = self.ARPTable[randomIP]
                sendingFrame = Frame(self.MAC, destMAC, "0x0800", sendingPacket)
                for port in self.node.ports.values():
                    self.node.send(port.name, sendingFrame)
        for waiting in self.ARPWait[:]:
            if waiting.payload.dest in self.ARPTable:
                destMAC = self.ARPTable[waiting.payload.dest]
                waiting.destMAC = destMAC
                for port in self.node.ports.values():
                    self.node.send(port.name, waiting)
                    break
                self.ARPWait.remove(waiting)