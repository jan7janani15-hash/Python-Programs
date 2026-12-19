import csv
with open("marks.csv","r") as f:
    reader=csv.reader(f)
    for row in reader:
        name=row[0]
        try:
            marks=list(map(int,row[1:]))
            if len(marks)!=5:
                raise ValueError
            for m in marks:
                if m<0 or m>100:
                    raise ValueError
            avg=sum(marks)/5
            print(name+":{:.1f}".format(avg))
        except ValueError:
            print(name+":Invalid marks")