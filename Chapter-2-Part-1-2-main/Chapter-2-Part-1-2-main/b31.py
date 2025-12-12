text = input("Nhập tin nhắn cần mã hóa: ")

cipher_text = ""
for char in text:
    if char.isupper():
        cipher_text += chr((ord(char) - 65 + 3) % 26 + 65)
    elif char.islower():
        cipher_text += chr((ord(char) - 97 + 3) % 26 + 97)
    else:
        cipher_text += char

# In kết quả
print("Tin nhắn sau khi mã hóa là:", cipher_text)
