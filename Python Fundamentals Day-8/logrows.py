total=0
rejected=0

with open("values.txt","r") as f:
    for i,line in enumerate(f,start=1):
        try:
            total += int(line.strip())
        except ValueError:
            rejected += 1
            with open("errors.log","a") as log:
                log.write(str(i)+"\n")
print("Total:{},Rejected:{}".format(total,rejected))
print("Added to errors.log:")

with open("errors.log","r") as f:
    print(f.read(),end="")