def clean_cities(names):
    result=[]
    for name in names:
        name=name.strip()
        if name!="":
            result.append(name.title())
    return result
names=["chennai","DELHI"," ","new delhi"]
result=clean_cities(names)
print(result)