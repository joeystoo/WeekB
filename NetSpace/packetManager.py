class Frame:
    def __init__(self, srcMAC, destMAC, etherType, payload):
        self.srcMAC = srcMAC
        self.destMAC = destMAC
        self.etherType = etherType
        self.payload = payload


class IPPacket:
    def __init__(self, src, dest, content):
        self.src = src
        self.dest = dest
        self.content = content

        
class ARPPacket:
    def __init__(self, op, senderMAC, senderIP, targetMAC, targetIP):
        self.op = op
        self.senderMAC = senderMAC
        self.senderIP = senderIP
        self.targetMAC = targetMAC
        self.targetIP = targetIP