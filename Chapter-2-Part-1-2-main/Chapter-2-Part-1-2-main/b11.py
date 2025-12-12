numlist = list()
while True :
    inp = input(" Nhap cac gia tri :")
    if inp == "done":
        break
    value = float(inp)
    numlist.append(value)
    
avr = sum(numlist) / len(numlist)
print(" Gia tri trung binh la :", avr)
print(numlist)
    