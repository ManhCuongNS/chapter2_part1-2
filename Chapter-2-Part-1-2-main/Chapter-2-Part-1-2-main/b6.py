# -*- coding: utf-8 -*-
"""
Created on Thu Oct  9 18:49:07 2025

@author: My PC
"""

st = input(" ENTER YOUR SENTENCE :")
sum_Upperchar = 0 
sum_Lowerchar = 0 
for i in st :
    if i.isupper():
        sum_Upperchar = sum_Upperchar +1
    elif i.islower():
        sum_Lowerchar = sum_Lowerchar + 1
print( " SO KI TU HOA LA : ", sum_Upperchar , " so ki tu thuong la :" , sum_Lowerchar)