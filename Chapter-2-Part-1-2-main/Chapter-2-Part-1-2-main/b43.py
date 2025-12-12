def so_sanh_chuoi(str1, str2):
    if len(str1) > len(str2):
        print("Chuỗi dài hơn là:", str1)
    elif len(str2) > len(str1):
        print("Chuỗi dài hơn là:", str2)
    else:
        print("Hai chuỗi có độ dài bằng nhau:")
        print(str1)
        print(str2)

chuoi1 = input("Nhập chuỗi thứ nhất: ")
chuoi2 = input("Nhập chuỗi thứ hai: ")
so_sanh_chuoi(chuoi1, chuoi2)
