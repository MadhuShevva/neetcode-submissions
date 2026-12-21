class MinStack:
    s1=[]
    s2=[]
    
    def __init__(self):
        self.s1,self.s2=[],[]

    def push(self, val: int) -> None:
        if not self.s1 or not self.s2 or self.s2[-1]>val :
            self.s2.append(val)
            #print(self.s2)
        else:
            self.s2.append(self.s2[-1])
        self.s1.append(val)
    def pop(self) -> None:
        self.s2.pop()
        return self.s1.pop()
        

    def top(self) -> int:
        return self.s1[-1]
        

    def getMin(self) -> int:
        return self.s2[-1]


        
