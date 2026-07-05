class LinkList:
    def __init__ (self, key, data, pointer=None):
        self.key = key
        self.pointer = pointer
        self.data = data
    
    def traverse(self):
        if self.pointer == None:
            return self
        return self.pointer.traverse()
    
    def find(self, key):
        if self.key == key:
            return self
        return self.pointer.find(key)

class HashMap:
    def __init__(self):
        self.maxCap = 10
        self.length = 0
        self.array = [None] * self.maxCap

    
    def myHash(self, hashStr):
        return (ord(hashStr[0]) * len(hashStr)) % self.maxCap
    
    def put(self, strVal, val):
        index = self.myHash(strVal)
        if self.array[index] == None:
            self.array[index] = LinkList(strVal, val)
        else:
            lastLink = self.array[index].traverse()
            lastLink.pointer = LinkList(strVal, val)
        self.reHash()

    def get(self, key):
        index = self.myHash(key)
        if self.array[index] == None:
            return
        link = self.array[index].find(key)
        return link.data
    
    def reHash(self):
        self.length = self.length + 1
        if self.length / self.maxCap < 0.75:
            return
        self.maxCap = self.maxCap * 2
        newArray = [None] * self.maxCap
        for i in self.array:
            link = i
            while link != None:
                key = link.key
                data = link.data
                index = self.myHash(key)
                if newArray[index] == None:
                    newArray[index] = LinkList(key, data)
                else:
                    lastLink = newArray[index].traverse()
                    lastLink.pointer = LinkList(key, data)
                link = link.pointer
        self.array = newArray




myMap = HashMap()

myMap.put(" jkghw", "this is the 1st hash")
myMap.put("hello", "this is the 2nd hash")
myMap.put("eiayarti", "this is the 3rd hash")
myMap.put(" wawaw", "this is the 4th hash")
myMap.put("lenbflakjh", "this is the 5th hash")
myMap.put("aegfui", "this is the 7th hash")
myMap.put("aejkhfgvk", "this is the 8th hash")
myMap.put("kahjegf", "this is the 9th hash")
myMap.put("ljkaghf", "this is the 10th hash")
myMap.put("hafapof", "this is the 11th hash")
myMap.put("hgfgf", "this is the 12th hash")
myMap.put("ekjfolkasalola", "this is the 13th hash")

print(myMap.get(" jkghw"))
print(myMap.get("hello"))
print(myMap.get("eiayarti"))
print(myMap.get(" wawaw"))
print(myMap.get("lenbflakjh"))
print(myMap.get("aegfui"))
print(myMap.get("aejkhfgvk"))
print(myMap.get("kahjegf"))
print(myMap.get("ljkaghf"))
print(myMap.get("hafapof"))
print(myMap.get("hgfgf"))
print(myMap.get("ekjfolkasalola"))
