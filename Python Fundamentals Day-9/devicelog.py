class DeviceLog:
    def __init__(self,id):
        self.id=id
    def longest_unique(self):
        seen=set()
        start=0
        longest=0
        for i in range(len(self.id)):
            while self.id[i] in seen:
                seen.remove(self.id[start])
                start+=1
            seen.add(self.id[i])
            count=i-start+1
            if count>longest:
                longest=count
        return longest
id=["A","B","C","B","D","A","D"]
obj=DeviceLog(id)
print(obj.longest_unique())