"""Chương trình menu dòng lệnh cho kho sách Fahasa. Chạy: python main.py"""

from kho_sach import (
    make_books,
    money,
    format_book,
    stock_summary,
    find_book,
    add_stock,
    add_book,
    sell_book,
    top_stock,
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def show_books(books):
    """Chức năng 1: hiển thị kho và tổng giá trị."""
    if not books:
        print("Kho sách đang trống.")
        return

    for index, book in enumerate(books, start=1):
        print(f"{index}. {format_book(book)}")

    total_books, total_quantity, total_value = stock_summary(books)

    print(
        f"Tổng: {total_books} đầu sách, "
        f"{total_quantity} cuốn, trị giá {money(total_value)}"
    )


def receive_menu(books):
    """Chức năng 2: nhập thêm sách hoặc thêm đầu sách mới."""
    code = input("Mã sách: ")
    book = find_book(books, code)

    if book is not None:
        print(f"Mã đã có: {book[1]} (tồn {book[2]}).")
        quantity = input("Số lượng nhập thêm: ")

        try:
            new_quantity = add_stock(book, quantity)
            print(f"Đã cộng thêm sách. Tồn mới: {new_quantity}.")
        except ValueError as error:
            print(f"Lỗi: {error}")

    else:
        title = input("Tên sách: ")
        price = input("Giá bán (đồng): ")
        quantity = input("Số lượng nhập: ")

        try:
            book = add_book(books, code, title, price, quantity)
            print(f"Đã thêm sách mới {book[0]}. " f"Kho có {len(books)} đầu sách.")
        except ValueError as error:
            print(f"Lỗi: {error}")


def sell_menu(books):
    """Chức năng 3: bán sách và hiển thị tồn còn lại."""
    code = input("Mã sách: ")
    quantity = input("Số lượng bán: ")

    try:
        book = sell_book(books, code, quantity)
        print(f"Đã bán. {book[1]} còn {book[2]} cuốn.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def top_menu(books):
    """Chức năng 4: hiển thị 3 sách tồn nhiều nhất."""
    if not books:
        print("Kho sách đang trống.")
        return

    print("Top 3 sách tồn nhiều nhất:")

    top_books = top_stock(books, 3)

    for index, book in enumerate(top_books, start=1):
        print(f"{index}. {format_book(book)}")


def main():
    """Vòng lặp menu chính."""
    books = make_books()

    show_menu()
    choice = input("Chọn chức năng (1-5): ").strip()

    while choice != "5":

        if choice == "1":
            show_books(books)

        elif choice == "2":
            receive_menu(books)

        elif choice == "3":
            sell_menu(books)

        elif choice == "4":
            top_menu(books)

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

    print("Đã đóng sổ kho. Hẹn gặp lại!")


if __name__ == "__main__":
    main()
