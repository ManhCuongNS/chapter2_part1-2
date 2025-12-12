def Tao_TD(Max):
    TD ={}
    for i in range(1, Max +1):
        TD[i] = i*i
        return TD

def Print_Item(TD):
    print(" Cac phan tu trong tu dien :")
    for key , value in TD.items():
        print( key , " :" , value)
        
def Print_Key(TD):
    print(" Cac khoa trong tu dien :")
    for key in TD.keys():
        print(key)
        
def Prin_Value(TD):
    print(" Cac gia tri trong phan tu :")
    for value in TD.values():
        print(value)
        
        