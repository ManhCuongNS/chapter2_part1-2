# -*- coding: utf-8 -*-
"""
Created on Thu Oct  9 22:31:48 2025

@author: My PC
"""



st = input(" Enter your sentence : ")

my_st =  st.split()

my_st.sort()

print(" Danh sach cac tu duoc tach va sap xep theo alphabe ")
for my in my_st:
    print(my)