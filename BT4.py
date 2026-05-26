try:
    tuoi = int(input("Nhập tuổi: "))
    huyet_ap = int(input("Nhập huyết áp tâm thu (mmHg): "))
    duong_huyet = int(input("Nhập đường huyết (mg/dL): "))
except ValueError:
    print("Dữ liệu nhập vào không hợp lệ")
    exit()

if tuoi < 0 or huyet_ap < 0 or duong_huyet < 0:
    print("Dữ liệu nhập vào không hợp lệ")
    exit()

if tuoi < 75:
    if 90 <= huyet_ap <= 140:
        if duong_huyet < 150:
            print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
        else:
            print("TỪ CHỐI PHẪU THUẬT: Đường huyết vượt quá giới hạn an toàn (< 150 mg/dL)")
    else:
        print("TỪ CHỐI PHẪU THUẬT: Huyết áp tâm thu nằm ngoài phạm vi an toàn (90 - 140 mmHg)")
else:
    print("TỪ CHỐI PHẪU THUẬT: Tuổi bệnh nhân không đạt yêu cầu (< 75 tuổi)")