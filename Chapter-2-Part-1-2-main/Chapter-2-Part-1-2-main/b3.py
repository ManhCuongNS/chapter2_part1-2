# -*- coding: utf-8 -*-
"""
Created on Wed Oct  8 09:56:10 2025

@author: My PC
"""

st = input(" Nhập chuỗi bất kì :")
st_search = input("  Nhập kí tự bất kì :")
if st_search in st :
    print(" Đã tìm thấy chuỗi , tại vị trí : " + str(st.find(st_search)))
else:
    print(" Not Found")
    
    