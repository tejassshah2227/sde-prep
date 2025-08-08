class Element:
    def __init__(self, key, val):
        self.key = key
        self.val = val

class HashMap:
    
    def __init__(self):
        self.hash = []
    
    def put(self, element):
        if type(element) is not list or len(element) !=2:
            raise Exception(f"Invalid type passed for type: {type(self)}. Expected list received {type(element)}")
        
        key, val  = element
        
        #if self.hash is not None:
        for element in self.hash:
            if element[0] == key:
                element[1] = val
                print(f"updated key {key} to val {val}")
                return
            
        self.hash.append([key, val])
        print(self.hash)

hashmap = HashMap() 
hashmap.put((1, 2))
hashmap.put([1, 3])
hashmap.put([2, 4])