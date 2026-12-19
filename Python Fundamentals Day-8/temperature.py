class RangeError(Exception):
    pass
text=0
range_error=0
valid=[]
with open("sensor.txt","r") as f:
    for line in f:
        try:
            temp=int(line.strip())
            if temp<-40 or temp>125:
                raise RangeError
            valid.append(temp)
        except ValueError:
            text += 1
        except RangeError:
            range_error += 1

with open("clean.txt","w") as f:
    for temp in valid:
        f.write(str(temp)+"\n")
print("Printed:Text={},Range={}".format(text,range_error))