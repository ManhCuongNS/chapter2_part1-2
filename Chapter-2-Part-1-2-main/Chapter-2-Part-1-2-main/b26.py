letter = input(" Nhap 1 chu cai :").lower()

if letter in ( 'a' , 'e', 'i' , 'o', 'u'):
    print( f"Chu cai '{letter}' la nguyen am ")
elif letter == 'y':
    print( " Chu cai y co the la nguyen am hoac phu am ")
else:
    print(f"Chu cai '{letter}' la phu am")