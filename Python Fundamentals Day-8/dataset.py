for i in range(3):
    name=input("Enter file name: ")
    try:
        with open(name,"r") as f:
            lines=f.readlines()
            count=0
            for line in lines:
                if line.strip():
                    count += 1
            print("Rows:",count)
            break
    except FileNotFoundError:
        print("File not found")
else:
    print("Limit reached") 