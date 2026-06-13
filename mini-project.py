import logging


def setup_logging():
    logging.basicConfig(
        filename="energy_system.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


def show_devices(devices):
    if not devices:
        print("\n[INFO] Hệ thống hiện chưa có thiết bị nào.\n")
        return

    print("\n{:<8} {:<25} {:<12} {:<12} {:<12}".format(
        "ID", "Location", "Old Index", "New Index", "Status"
    ))
    print("-" * 75)

    for device in devices:
        print(
            f"{device['id']:<8}"
            f"{device['location']:<25}"
            f"{device['old_index']:<12}"
            f"{device['new_index']:<12}"
            f"{device['status']:<12}"
        )


def find_device_by_id(devices, device_id):
    for device in devices:
        if device["id"].lower() == device_id.lower():
            return device
    return None


def update_indices(devices):
    device_id = input("Nhập mã thiết bị: ").strip()

    device = find_device_by_id(devices, device_id)

    if not device:
        print("[ERR-E01] Không tìm thấy mã thiết bị.")
        return

    while True:
        try:
            old_index = int(input("Nhập chỉ số cũ: "))
            new_index = int(input("Nhập chỉ số mới: "))

            if new_index < old_index:
                print("[ERR-E02] Chỉ số mới không được nhỏ hơn chỉ số cũ.")
                continue

            device["old_index"] = old_index
            device["new_index"] = new_index

            logging.info(
                f"Cập nhật chỉ số cho thiết bị {device_id}: "
                f"{old_index} -> {new_index}"
            )

            print("[SUCCESS] Cập nhật chỉ số thành công.")
            return

        except ValueError:
            print("[ERR] Vui lòng nhập số hợp lệ.")


def activate_overload(devices):
    device_id = input("Nhập mã thiết bị cần kiểm tra: ").strip()

    device = find_device_by_id(devices, device_id)

    if not device:
        print("[ERR-E01] Không tìm thấy mã thiết bị.")
        return

    if device["status"] == "Overload":
        print("[ERR-E04] Thiết bị đã ở trạng thái Overload.")
        return

    consumption = device["new_index"] - device["old_index"]

    if consumption > 5000:
        device["status"] = "Overload"

        logging.warning(
            f"Thiết bị {device['id']} vượt ngưỡng tiêu thụ "
            f"({consumption} kWh)"
        )

        print("[WARNING] Thiết bị đã được chuyển sang trạng thái Overload.")
    else:
        print("[INFO] Thiết bị chưa vượt ngưỡng quá tải.")


def calculate_energy_financials(devices):
    total_consumption = 0

    for device in devices:
        total_consumption += (
            device["new_index"] - device["old_index"]
        )

    price_per_kwh = 3000
    total_cost = total_consumption * price_per_kwh

    discount_percent = 0

    if total_consumption >= 50000:
        discount_percent = 3

    total_cost_after_discount = (
        total_cost * (100 - discount_percent) / 100
    )

    return (
        total_consumption,
        discount_percent,
        total_cost_after_discount
    )


def show_financial_report(devices):
    total_kwh, discount, total_cost = calculate_energy_financials(devices)

    print("\n========== BÁO CÁO NĂNG LƯỢNG ==========")
    print(f"Tổng lượng điện tiêu thụ : {total_kwh:,} kWh")
    print(f"Chiết khấu áp dụng       : {discount}%")
    print(f"Tổng chi phí phải trả    : {total_cost:,.0f} VND")
    print("========================================\n")


def display_menu():
    print("""
========== HỆ THỐNG GIÁM SÁT NĂNG LƯỢNG ==========
1. Xem danh sách thiết bị
2. Cập nhật chỉ số điện tiêu thụ
3. Kích hoạt cảnh báo quá tải
4. Tính tổng lượng điện & chi phí
5. Thoát chương trình
=================================================
""")


def main():
    setup_logging()
    devices = [
        {
            'id': 'M01',
            'location': 'Mechanical Shop A',
            'old_index': 1200,
            'new_index': 4500,
            'status': 'Normal'
        },
        {
            'id': 'M02',
            'location': 'Assembly Line B',
            'old_index': 2300,
            'new_index': 8500,
            'status': 'Overload'
        },
        {
            'id': 'M03',
            'location': 'Packaging Area',
            'old_index': 5000,
            'new_index': 12000,
            'status': 'Normal'
        }
    ]

    while True:
        display_menu()

        try:
            choice = int(input("Chọn chức năng (1-5): "))
            match choice:
                case 1:
                    show_devices(devices)

                case 2:
                    update_indices(devices)

                case 3:
                    activate_overload(devices)

                case 4:
                    show_financial_report(devices)

                case 5:
                    print("\nCảm ơn đã sử dụng hệ thống.")
                    print("Tạm biệt!\n")
                    logging.info("Chương trình đã kết thúc.")
                    break
                case _:
                    print("[ERR] Chỉ được chọn từ 1 đến 5.")
        except ValueError:
            print("[ERR] Vui lòng nhập một số từ 1 đến 5.")


if __name__ == "__main__":
    main()

