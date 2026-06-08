list_cauthu = [
    {
        "ma" : "CT007",
        "ten" : "nguyen quang hai",
        "sotran" : 10,
        "soban" : 5,
        "sokientao" :4,
        "hieusuat" : 15,
        "phanloai" : "cho mượn"
    }
]

def hieu_suat(a,b,c):
    hieusuat = int(a)+int(b*3)+int(c*2)
    return hieusuat

def phan_loai(hieusuat):
    if hieusuat < 15:
        return "cân thanh lý / cho mượn"
    elif 15 >= hieusuat < 30:
        return "dự bị chiến lược"
    elif 30 >= hieusuat < 50:
        return "trụ cột đội bóng"
    else:
        return "ngôi sao đẳng cấp"

def check_sotran(score):
    if not score.isdigit():
        return False
    if int(score) < 0 or int(score) >= 50:
        return False
    return True

def check(scores):
    if not scores.isdigit():
        return False
    if int(scores) < 0 :
        return False
    return True

def danh_sach(danhsach):
    for index,value in enumerate(danhsach,start=1):
        print(f"stt {index} | mã cầu thủ : {value["ma"]} | tên cầu thủ : {value["ten"]} | số trận : {value["sotran"]} | số bàn : {value["soban"]}"
              f"| số kiến tạo : {value["sokientao"]} | hiệu suất : {value["hieusuat"]} | phân loại cầu thủ : {value["phanloai"]}")
        

def them_cauthu(themcauthu):
    while True:
        new_ma = input("nhập mã cầu thủ mới : ")
        if new_ma == "":
            print("mã cầu thủ không được để trống")
            continue
        flag = 1
        for value in themcauthu:
            if new_ma == value["ma"]:
                flag = 0
                break
        if flag == 0 :
            print("mã cầu thủ  không được trùng")
            continue
    
        while True:
            new_ten = input("nhập tên cầu thủ mới : ")
            if new_ten == "":
                print("tên không đươc để trống")
                continue
            break
        while True:
            new_sotran = input("nhập số trận càu thủ : ")
            if check_sotran(new_sotran) == False:
                print("không hợp lệ")
                continue
            break
        while True:
            new_ban = input("nhập số bàn thắng : ")
            if check(new_ban) == False:
                print("không hợp lệ")
                continue
            break
        while True:
            new_kientao = input("nhập số kiến tạo : ")
            if check(new_kientao) == False:
                print("không hợp lệ")
                continue
            break
        themcauthu.append({
                            "ma" : new_ma,
                            "ten" : new_ten,
                            "sotran" : new_sotran,
                            "soban" : new_ban,
                            "sokientao" : new_kientao,
                            "hieusuat" : hieu_suat(int(new_sotran),int(new_ban),int(new_kientao)),
                            "phanloai" : phan_loai(hieu_suat(int(new_sotran),int(new_ban),int(new_kientao)))
                        }) 
        break
    print("thêm cầu thủ thành công")


        

    




while True:
    choice = input("""
    1. hiển thị danh sách cầu thủ
    2. tiếp nhận cầu thủ mới
    3. cập nhật thông tin và chỉ số
    4. xóa cầu thủ
    5. tìm kiếm thống kê
    6. thống kê phân loại phong độ
    7. đánh giá phong dộ tự động
    8. thoát
""")
    match choice :
        case "1" :
            danh_sach(list_cauthu)
        case "2" :
            them_cauthu(list_cauthu)
        case "8":
            print("hẹn gặp lại")
            break
        case _:
            print("nhập lại")