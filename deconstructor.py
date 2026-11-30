class add():
    def __init__(self,a,b):
        self.a = a
        self.b = b
    def add(self):
        print(self.a + self.b)
    def __del__(self):
        print("OBJECT IS DELETED")
a=add(10,20)
a.add()
