products = [
    {
        "id": 'TS001',
        "product_name": "May tinh Dell XPS 15",
        "user": "Phòng Công Nghệ",
        "price_when_new": 35000000,
        "usefull_year": 5,
        "useless_year": 2,
        "price_when_old": 21000000,
        "status": "Khấu hao nhanh"
    }
]

def auto_calc():
    for product in products:
        useless = product["price_when_new"] / product["usefull_year"]
        product["price_when_old"] = product["price_when_new"] - (useless * product["useless_year"]) 
        return

def auto_status():
    for product in products:
        if product["useless_year"] / product["usefull_year"] == 0:
            product["status"] = "Mới mua"
        elif product["useless_year"] / product["usefull_year"] <= 0.3:
            product["status"] = "Ổn định"
        elif product["useless_year"] / product["usefull_year"] < 1:
            product["status"] = "Khấu hao nhanh"
        elif product["useless_year"] / product["usefull_year"] >= 1:
            product["status"] = "Hết khấu hao"

# case 1
def show_list(products):
    print("Hiển thị danh sách tài sản: ")
    print(f"{'Mã TS':<6}| {'Tên tài sản':<25}| {'Người sử dụng':<20}| {'Nguyên giá':<12}| {'Năm hữu ích':<13}| {'Năm đã khấu hao':<16}| {'Giá trị còn lại':<20}| {'Trạng thái'}")
    for product in products:
        print(f"{product["id"]:<6}| {product["product_name"]:<25}| {product["user"]:<20}| {product["price_when_new"]:<12}| {product["usefull_year"]:<13}| {product["useless_year"]:<16}| {product["price_when_old"]:<20}| {product["status"]}")

# case 2:
def add_product():
    id = input("Nhập Mã TS: ")
    name = input("Nhập Tên tài sản: ")
    user = input("Nhập Phòng ban sử dụng: ")
    price = float(input("Nhập Nguyên giá: "))
    usefull_year = float(input("Nhập Số năm sử dụng hữu ích: "))
    useless_year = float(input("Nhập Số năm đã khấu hao: "))

    new_product = {
        "id": id,
        "product_name": name,
        "user": user,
        "price_when_new": price,
        "usefull_year": usefull_year,
        "useless_year": useless_year,
        "price_when_old": auto_calc(),
        "status": auto_status()
    }

    products.append(new_product)
    print("Khai báo tài sản mới thành công.")
    
# case 3
def update_product(products):
    id = input("Nhập Mã TS cần cập nhật: ")
    found = False
    for product in products:
        if product["id"] == id:
            update_user = input("Nhập lại Người/Phòng ban sử dụng: ")
            update_price = float(input("Nhập lại  Nguyên giá: "))
            update_usefull_year = float(input("Nhập lại Số năm hữu ích: "))
            update_useless_year = float(input("Nhập lại Số năm thực tế đã khấu hao: "))

            product["user"] = update_user
            product["price_when_new"] = update_price
            product["usefull_year"] = update_usefull_year
            product["useless_year"] = update_useless_year
        elif found == False:
            print("Mã TS không tồn tại.")

# case 4
def delete_product(products):
    id = input("Nhập Mã TS cần cập nhật: ")
    found = False
    for product in products:
        if product["id"] == id:
            confirm = input("Bạn có chắc muốn xóa tài sản này khỏi danh mục không? (Y/N)").lower()
            if confirm == "y":
                products.remove(product)
            elif confirm == "n":
                print("Hủy xóa tài sản.")
            else:
                print("Vui lòng chọn y hoặc n ")
        elif found == False:
            print("Mã TS không tồn tại.")

# case 5
def find_product(products):
    find_option = input(""" 
Nhập phương án tìm tài sản:
1. Tìm chính xác theo Mã TS
2. Tìm gần đúng (không phân biệt hoa thường) theo Tên tài sản/Thiết bị
> Chọn phương án: """)
    
    match find_option:
        case '1':
            id = input("Nhập Mã TS cần tìm: ")
            found = False
            for product in products:
                if product["id"] == id:
                    print(product)
                elif found == False:
                    print("Mã TS không tồn tại.")
        case '2':
            name = input("Nhập tên TS cần tìm: ")
            found = False
            for product in products:
                if name in product["product_name"]:
                    print(product)
                elif found == False:
                    print("TS không tồn tại.")            
        case _:
            print("Lỗi lựa chọn không hợp lệ")
    

# case 6
def show_status(products):
    new = 0
    good = 0
    old = 0
    useless = 0 

    for product in products:
        if product["useless_year"] / product["usefull_year"] == 0:
            new += 1
        elif product["useless_year"] / product["usefull_year"] <= 0.3:
            good += 1
        elif product["useless_year"] / product["usefull_year"] < 1:
            old += 1
        elif product["useless_year"] / product["usefull_year"] >= 1:
            useless += 1

    print("Thống kê trạng thái tài sản:")
    print(f"Số tài sản mới mua: {new}")
    print(f"Số tài sản ổn định: {good}")
    print(f"Số tài sản khấu hao nhanh: {old}")
    print(f"Số tài sản hết khấu hao (Chờ thanh lý): {useless}")

# case 7
def auto_calc_and_status():
    auto_calc()
    auto_status()

def main():
    while True:
        choice = input("""
==============================
        MENU QUẢN LÝ
==============================
1. Hiển thị danh sách tài sản
2. Khai báo tài sản mới
3. Cập nhật thời gian khấu hao
4. Xóa tài sản khỏi danh mục
5. Tìm kiếm tài sản
6. Thống kê trạng thái tài sản
7. Tính toán khấu hao tự động
8. Thoát chương trình
==============================
> Nhập lựa chọn: """)
        match choice:
            case '1':
                show_list(products)
            case '2':
                add_product()
            case '3':
                update_product(products)
            case '4':
                delete_product(products)
            case '5':
                find_product(products)
            case '6':
                show_status(products)
            case '7':
                auto_calc_and_status()
            case '8':   
                print("Thoát chương trình thành công.")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
main()