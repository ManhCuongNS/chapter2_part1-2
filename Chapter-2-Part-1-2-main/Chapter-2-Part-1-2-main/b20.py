x = int(input(" Nhap so can tinh giai thua :"))


def giaithua(x):
    if x == 0 :
        return 1
    return x * giaithua(x -1)

print("Ket qua cua giai thua ", x," la :",giaithua(x))