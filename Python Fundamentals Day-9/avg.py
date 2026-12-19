class MovingAverage:
    def __init__(self,k):
        self.k=k
        self.values=[]
        self.total=0
    def add(self,value):
        self.values.append(value)
        self.total+=value
        if len(self.values)>self.k:
            self.total-=self.values.pop(0)
        return self.total/len(self.values)
k=3
readings=[4,8,3,10,2]
obj=MovingAverage(k)
result=[]
for value in readings:
    avg=obj.add(value)
    result.append("{:.2f}".format(avg))
print(result)