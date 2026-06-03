product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:

    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input("Chọn chức năng: ").strip()

    match choice:

        case "1":

            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")

            else:

                print("\nDanh sách sản phẩm hiện tại:")

                for index, product in enumerate(product_list, start=1):

                    if product["quantity"] == 0:
                        status = "Hết hàng"
                    elif product["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"

                    print(
                        f"{index}. "
                        f"Mã SP: {product['product_id']} | "
                        f"Tên: {product['product_name']} | "
                        f"Giá: {product['price']} | "
                        f"Tồn kho: {product['quantity']} | "
                        f"Đã bán: {product['sold']} | "
                        f"Trạng thái: {status}"
                    )

        case "2":

            product_id = input(
                "Nhập mã sản phẩm khách muốn mua: "
            ).strip().upper()

            product_found = None

            for product in product_list:
                if product["product_id"] == product_id:
                    product_found = product
                    break

            if product_found is None:
                print("Không tìm thấy sản phẩm cần bán")
                continue

            buy_quantity_text = input("Nhập số lượng khách mua: ")

            if not buy_quantity_text.isdigit():
                print("Số lượng mua không hợp lệ")
                continue

            buy_quantity = int(buy_quantity_text)

            if buy_quantity <= 0:
                print("Số lượng mua không hợp lệ")
                continue

            if buy_quantity > product_found["quantity"]:
                print("Số lượng trong kho không đủ để bán")
                continue

            product_found["quantity"] -= buy_quantity
            product_found["sold"] += buy_quantity

            total_price = (
                buy_quantity * product_found["price"]
            )

            print(
                f"Khách cần thanh toán: {total_price}"
            )

        case "3":

            product_id = input(
                "Nhập mã sản phẩm cần nhập thêm: "
            ).strip().upper()

            product_found = None

            for product in product_list:
                if product["product_id"] == product_id:
                    product_found = product
                    break

            if product_found is None:
                print("Không tìm thấy sản phẩm cần nhập kho")
                continue

            import_quantity_text = input("Nhập số lượng nhập thêm: ")

            if not import_quantity_text.isdigit():
                print("Số lượng nhập kho không hợp lệ")
                continue

            import_quantity = int(import_quantity_text)

            if import_quantity <= 0:
                print("Số lượng nhập kho không hợp lệ")
                continue

            product_found["quantity"] += import_quantity

            print("Nhập kho thành công")

        case "4":

            total_revenue = 0
            max_sold = 0
            best_seller = ""

            print(
                "\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY ====="
            )

            for index, product in enumerate(product_list, start=1):

                revenue = (
                    product["price"] * product["sold"]
                )

                total_revenue += revenue

                print(
                    f"{index}. "
                    f"{product['product_name']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Doanh thu: {revenue}"
                )

                if product["sold"] > max_sold:
                    max_sold = product["sold"]
                    best_seller = product["product_name"]

            if total_revenue == 0:
                print("Chưa có doanh thu phát sinh")
            else:
                print(f"\nTổng doanh thu: {total_revenue}")
                print(
                    f"Sản phẩm bán chạy nhất: {best_seller}"
                )

        case "5":

            print("Thoát chương trình.")
            break

        case _:

            print(
                "Lựa chọn không hợp lệ, vui lòng nhập lại!"
            )
