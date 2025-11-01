import time

marks=[]
while True:
    time.sleep(1)
    no=int(input("\n\nEnter the option:\n1. INSERT \n2. REMOVE \n3.DISPLAY \n4.EXIT \n OPTION:"))
    if no==1:
        marks.append(int(input("ENTER MARK: ")))
    if no==2:
        marks.pop()
    if no==3:
        print(marks)
    if no==4:
        break







