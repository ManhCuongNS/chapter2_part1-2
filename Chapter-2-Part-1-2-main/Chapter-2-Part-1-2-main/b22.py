def danhsach():
    ds = list()
    for i in range(1,21):
        ds.append(i**2)
    print(ds[:5] + ds[len(ds)-5:])
danhsach()