"""Chương trình menu dòng lệnh đơn thuốc An Khang. Chạy: python main.py"""
from don_thuoc import make_book, add_order, orders_of, top_medicine, cancel_order


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AN KHANG - ĐƠN THUỐC =====")
    print("1. Tạo đơn")
    print("2. Tra cứu theo khách")
    print("3. Hủy đơn")
    print("4. Thoát")


def create_order(book):
    """Chức năng 1: nhập số điện thoại, dòng thuốc và tạo đơn."""
    phone_text = input("Số điện thoại: ")
    items_text = input("Thuốc: ")
    try:
        print("Đã tạo đơn " + add_order(book, phone_text, items_text) + ".")
    except ValueError as error:
        print("Lỗi: " + str(error))


def look_up(book):
    """Chức năng 2: menu phụ tra cứu theo khách."""
    phone_text = input("Số điện thoại: ")
    print("1. Danh sách đơn  2. Thuốc mua nhiều nhất")
    choice = input("Chọn: ").strip()
    try:
        match choice:
            case "1":
                print("Các đơn: " + ", ".join(orders_of(book, phone_text)))
            case "2":
                medicine, total = top_medicine(book, phone_text)
                print(f"Mua nhiều nhất: {medicine} ({total})")
            case _:
                print("Lựa chọn không hợp lệ.")
    except ValueError as error:
        print("Lỗi: " + str(error))


def cancel(book):
    """Chức năng 3: hủy đơn theo mã."""
    order_text = input("Mã đơn: ")
    try:
        print("Đã hủy đơn của khách " + cancel_order(book, order_text) + ".")
    except ValueError as error:
        print("Lỗi: " + str(error))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    book = make_book()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        match choice:
            case "1":
                create_order(book)
            case "2":
                look_up(book)
            case "3":
                cancel(book)
            case "4":
                print(f"Đang lưu {len(book['orders'])} đơn. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
