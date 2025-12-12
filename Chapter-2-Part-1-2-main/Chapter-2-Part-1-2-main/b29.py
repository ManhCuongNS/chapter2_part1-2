a = float(input("Nhập độ dài cạnh thứ nhất: "))
b = float(input("Nhập độ dài cạnh thứ hai: "))
c = float(input("Nhập độ dài cạnh thứ ba: "))

if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("Đây là tam giác đều.")
    elif a == b or b == c or a == c:
        print("Đây là tam giác cân.")
    else:
        print("Đây là tam giác thường.")
else:
    print("Ba cạnh này không tạo thành một tam giác hợp lệ.")
