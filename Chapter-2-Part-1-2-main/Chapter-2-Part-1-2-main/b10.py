
st = input(" Nhập các chữ số : ")

number  = st.split()

number  = [float(x ) for x in number  ]

avr = sum(number) / len(number)

print(" Gía trị trung bình :" , avr )