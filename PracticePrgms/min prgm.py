a=[10, 5, 20, 3, 15]
small=a[0]
for i in a:
    if i<small:
        small=i
print("Minimum number:",small)