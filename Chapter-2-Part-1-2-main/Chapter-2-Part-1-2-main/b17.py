chuoi = input(" Nhap cac ki tu : ")
d = {"chu_cai": 0 , "chu_so" :  0}
for ch in chuoi:
    if ch.isalpha() == True:
        d["chu_cai"] += 1 
    elif ch.isdigit() == True:
        d["chu_so"] += 1
    else:
        pass
print("So chu cai la :",d["chu_cai"])
print("So chu so la :", d["chu_so"])