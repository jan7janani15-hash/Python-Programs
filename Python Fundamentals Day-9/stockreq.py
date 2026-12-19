class Product:
    def __init__(self,name,stock):
        self.name=name
        self.stock=stock
    def sell(self,quantity):
        if quantity<=0 or quantity>self.stock:
            return False
        else:
            self.stock-=quantity
            return True
pen=Product("Pen",10)
book=Product("Book",5)
products={"Pen":pen,"Book":book}
requests=[("Pen", 6), ("Book", 7), ("Pen", 5), ("Book", 2)]
rejected=[]
for i in range(len(requests)):
    name,quantity=requests[i]
    if products[name].sell(quantity)==False:
        rejected.append(i+1)
print("Rejected:",rejected)
print("Pen:{},Book:{}".format(pen.stock,book.stock))