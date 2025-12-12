# -*- coding: utf-8 -*-
"""
Created on Thu Oct  9 22:14:49 2025

@author: My PC
"""

st1 = """ @#$%^&*()+"""

my_st = input(" Enter  your sentence : ")

st2 = ""
for char in my_st:
    if char not in st1:
        st2 = st2 + char 
print(st2)