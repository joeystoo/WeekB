class Port:
    def __init__(self, parent, name):
        self.parent = parent
        self.linkTo = None
        self.name = name
    def link(self, port):
        self.linkTo = port