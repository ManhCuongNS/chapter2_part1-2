thang = input("Nhập tên tháng : ").lower()

if thang in ("january", "march", "may", "july", "august", "october", "december"):
    print(f"Tháng {thang.title()} có 31 ngày.")
elif thang in ("april", "june", "september", "november"):
    print(f"Tháng {thang.title()} có 30 ngày.")
elif thang == "february":
    print(f"Tháng {thang.title()} có 28 hoặc 29 ngày (tùy năm nhuận).")
else:
    print("Tên tháng không hợp lệ! Vui lòng nhập đúng tên tháng bằng tiếng Anh.")
