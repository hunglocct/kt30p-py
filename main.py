import logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='log.log',
    encoding='utf-8'
)
product_db = [
    {
        "product_id": "P01",
        "product_name": "Coca Cola",
        "price": 15000,
        "quantity": 15
    },
    {
        "product_id": "P02",
        "product_name": "Pepsi",
        "price":12000,
        "quantity": 20
    },
{
        "product_id": "P03",
        "product_name": "Sprite",
        "price": 20000,
        "quantity": 18
    }
]
def display_products():
    if not product_db:
        print("Không có sp")
        logging.warning("User viewed product list")
        return
    sorted_products = sorted(
        product_db,
        key=lambda x: x["price"],
        reverse=True
    )
    print("STT| ID | TÊN SẢN PHẨM | GIÁ | SỐ LƯỢNG")
    for product in sorted_products:
        print(f"{product["product_id"]} | {product["product_name"]} | {product['price']} | {product['quantity']}")
def check_id():
    nhap = input("Nhập ID: ").strip().upper()
    for i, user in enumerate(product_db):
        if nhap == user["product_id"]:
            return True, nhap, i
    return False, nhap, -1

def add_product():
    id = check_id()
    if not id[0]:
        while True:
            ten = input("Nhap ten sp").strip().title()
            if ten:
                break
        while True:
            gia = input("Nhap gia").strip()
            if gia.isdigit():
                gia = int(gia)
                break
            else:
                logging.warning(f"Invalid price input")
        while True:
            sl = input("Nhap sl").strip()
            if sl.isdigit():
                sl = int(sl)
                break
            else:
                logging.warning(f"Invalid price input")
        product_db.append({
            "product_id": id[1],
            "product_name": ten,
            "price": gia,
            "quantity": sl
        })
    else:
        logging.warning(f"Duplicate product ID{id[1]}")
        print(f"Duplicate product ID{id[1]}")


def update_product():
    id = check_id()
    if id[0]:
        while True:
            ten = input("Nhap ten sp").strip().title()
            if ten:
                break
        while True:
            gia = input("Nhap gia").strip()
            if gia.isdigit():
                gia = int(gia)
                break
            else:
                logging.warning(f"Invalid price input")
        while True:
            sl = input("Nhap sl").strip()
            if sl.isdigit():
                sl = int(sl)
                break
            else:
                logging.warning(f"Invalid price input")
        product_db[id[2]] = {
            "product_id": id[1],
            "product_name": ten,
            "price": gia,
            "quantity": sl
        }
        logging.info(f"Updated product id{id[2]}")
    else:
        logging.warning(f"Product P99 not found")
        print(f"Product P99 not found")

while True:
    match input("""===== HỆ THỐNG QUẢN LÝ SẢN PHẨM =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm
3. Cập nhật sản phẩm
4. Thoát
==============================
Chọn chức năng:"""):
        case "1":
            display_products()
        case "2":
            add_product()
        case "3":
            update_product()
        case "4":
            print("Cảm ơn bạn đã sử dụng chương trình.")
            logging.info("System closed.")
            break
        case _:
            print("nhap nguu")
