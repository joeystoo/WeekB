class Node:
    def __init__(self, name):
        self.connections = {}
        self.dist = float('inf')
        self.pointBack = None
        self.name = name
        nameDict[self.name] = self
    
    def connect(self, nodes, distances):
        for i in range(len(nodes)):
            self.connections[nodes[i]] = distances[i]
            nodes[i].backConnect([self], [distances[i]])
    
    def backConnect(self, nodes, distances):
        for i in range(len(nodes)):
            self.connections[nodes[i]] = distances[i]

    def getLength(self, node):
        return self.connections[node]
    
    def printDict(self):
        print(self.connections)

def recursion(start, end, avoid):
    for i in start.connections.keys():
        if avoid != i:
            if i.dist > start.dist + start.connections[i]:
                i.dist = start.connections[i] + start.dist
                i.pointBack = start
                if start == end:
                    return end
                recursion(i, end, avoid)

def pathFind(start, end, avoid=None):
    start.dist = 0
    return recursion(start, end, avoid)

def getPath(end, l):
    l.insert(0, end)
    if end.pointBack == None:
        return l
    getPath(end.pointBack, l)
    return l

def findAlt(l, start, end):
    path = []
    dist = []
    for i in l:
        if i != start and i != end:
            pathFind(start, end, i)
            path.append(getPath(end, []))
            dist.append(end.dist)
    minVal = min(dist)
    return path[dist.index(minVal)]

        


nameDict = {}

A = Node("A")
B = Node("B")
C = Node("C")
D = Node("D")
E = Node("E")
F = Node("F")

A.connect([B, D], [10, 5])
B.connect([C, E, D], [2, 6, 3])
D.connect([E], [7])
C.connect([E, F], [1, 10])
E.connect([F], [3])

while True:
    point1 = nameDict[input()]
    point2 = nameDict[input()]


    pathFind(point1, point2)
    print("-"*40)
    myPath = getPath(point2, [])
    for i in myPath:
        print(i.name)

    print("---or---")

    for i in nameDict.values():
        i.dist = float('inf')


    myPath = findAlt(myPath, point1, point2)
    for i in myPath:
        print(i.name)
