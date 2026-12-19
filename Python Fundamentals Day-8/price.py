try:
    with open("sales.csv","r") as f:
        data=f.readline().split(",")
        amount=int(data[0])
        items=int(data[1])
        price=amount/items
except FileNotFoundError:
    print("File not found")
except ValueError:
    print("Invalid number")
except ZeroDivisionError:
    print("Division by zero")
else:
    print("Price:{:.2f}".format(price))