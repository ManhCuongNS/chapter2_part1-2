# -*- coding: utf-8 -*-
"""
Created on Thu Oct  9 21:02:09 2025

@author: My PC
"""

num = int(input(" Nhap so bat ki :"))
n = len(str(num))
sum = 0 
temp = num
while temp > 0 :
    digit =  temp % 10
    sum = sum + ( digit **n)
    temp = temp // 10
if  sum == num :
    print(num ," la so amstrong")
else:
    print (num , " khong la so amstrong")
    