# -*- coding: utf-8 -*-
"""
Created on Wed Oct  8 14:00:50 2025

@author: My PC
"""


n = int(input(" Nhập giá trị lớn hơn 0 :"))
sum = 0 
for i in  range(1,n+1):
    sum = sum + float(float(i) / (i+1))
print(sum)