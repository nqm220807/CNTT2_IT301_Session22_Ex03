"""Chương trình menu dòng lệnh lọc sản phẩm theo giá Nguyễn Kim. Chạy: python main.py"""
from loc_gia import make_catalog, money, check_price, in_range, below, at_least, suggest, add_product


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====")
    print("1. Xem danh mục")
    print("2. Lọc theo giá")
    print("3. Gợi ý theo ngân sách")
    print("4. Thêm sản phẩm")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. NK1007 | Nồi chiên không dầu | 2.490.000đ" và dòng tổng."""
    for k, (price, code, name) in enumerate(rows, 1):
        print("%d. %s | %s | %s" % (k, code, name, money(price)))
    print("Có %d sản phẩm" % len(rows))


def format_product(product):
    """Định dạng một sản phẩm cho dòng gợi ý, hoặc trả 'không có' nếu None."""
    if product is None:
        return "không có"
    price, code, name = product
    return f"{code} | {name} | {money(price)}"


def filter_menu(catalog):
    """Menu phụ lọc giá: 1 trong khoảng, 2 dưới mức giá, 3 từ mức giá trở lên, 4 quay lại."""
    print("1. Trong khoảng giá")
    print("2. Dưới mức giá")
    print("3. Từ mức giá trở lên")
    print("4. Quay lại")
    sub_choice = input("Chọn cách lọc (1-4): ").strip()

    try:
        if sub_choice == "1":
            low = check_price(input("Giá từ: "))
            high = check_price(input("Giá đến: "))
            show_rows(in_range(catalog, low, high))
        elif sub_choice == "2":
            price = check_price(input("Mức giá: "))
            show_rows(below(catalog, price))
        elif sub_choice == "3":
            price = check_price(input("Mức giá: "))
            show_rows(at_least(catalog, price))
        elif sub_choice == "4":
            return
        else:
            print("Lỗi: Lựa chọn lọc phải từ 1 đến 4")
    except ValueError as error:
        print(f"Lỗi: {error}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    catalog = make_catalog()
    codes = {code for _, code, _ in catalog}

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            show_rows(catalog)
        elif choice == "2":
            filter_menu(catalog)
        elif choice == "3":
            try:
                budget = check_price(input("Ngân sách: "))
                best_affordable, cheapest_over = suggest(catalog, budget)
                print(f"Vừa túi tiền nhất: {format_product(best_affordable)}")
                print(f"Rẻ nhất vượt ngân sách: {format_product(cheapest_over)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            try:
                price_text = input("Giá sản phẩm: ")
                code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")
                product, insert_idx = add_product(catalog, codes, price_text, code, name)
                print(f"Đã thêm {product[1]} ở vị trí {insert_idx + 1}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            print(f"Danh mục có {len(catalog)} sản phẩm. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
