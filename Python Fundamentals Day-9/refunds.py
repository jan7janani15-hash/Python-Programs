def store_totals(sales):
    totals = {}
    for name, amount in sales:
        if name in totals:
            totals[name] += amount
        else:
            totals[name] = amount
    return totals

def top_store(totals):
    top = ""
    highest = -1

    for name in totals:
        if totals[name] > highest:
            highest=totals[name]
            top=name
        elif totals[name]==highest and name < top:
            top=name
    return top,totals[top]
sales=[("B",500),("A",300),("B",-150),("A",50)]
totals = store_totals(sales)
name, amount = top_store(totals)
print("Top store:",name)
print("Net sales:",amount)