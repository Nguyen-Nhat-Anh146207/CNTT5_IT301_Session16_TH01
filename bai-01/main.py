"""Chương trình menu dòng lệnh bảng giá Bách Hóa Xanh. Chạy: python main.py"""
from bang_gia import make_items, add_item, update_price, sort_by_price, cheapest


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BÁCH HÓA XANH - BẢNG GIÁ RAU CỦ =====")
    print("1. Xem bảng giá (thấp đến cao)")
    print("2. Thêm mặt hàng")
    print("3. Đổi giá")
    print("4. Xem k món rẻ nhất")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. Hành lá - 8000 đ/kg"."""
    for k, (name, price) in enumerate(rows, 1):
        print("%d. %s - %d đ/kg" % (k, name, price))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    items = make_items()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            show_rows(sort_by_price(items))
        elif choice == "2":
            name = input("Tên mặt hàng: ")
            price_text = input("Giá (đồng/kg): ")
            try:
                added = add_item(items, name, price_text)
                print(f"Đã thêm {added}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            name = input("Tên mặt hàng: ")
            price_text = input("Giá mới (đồng/kg): ")
            try:
                item_name, old_price, new_price = update_price(items, name, price_text)
                print(f"Đã đổi giá {item_name}: {old_price} -> {new_price}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            k_text = input("Số mặt hàng rẻ nhất: ")
            try:
                show_rows(cheapest(items, k_text))
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            print(f"Đang có {len(items)} mặt hàng. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
