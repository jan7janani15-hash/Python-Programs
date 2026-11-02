a=[2,5,8,11,15,17,20]
for i in a:
    c=0
    for j in range(1,i+1):
        if i%j==0:
            c=c+1
    if c==2:
        print(i)