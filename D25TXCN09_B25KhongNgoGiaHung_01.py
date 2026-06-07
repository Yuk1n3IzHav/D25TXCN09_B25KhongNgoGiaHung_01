import json
import os

students = []

while True:
    print("\n===== QUẢN LÝ SINH VIÊN =====")
    print("1. Hiển thị danh sách sinh viên")
    print("2. Thêm mới sinh viên")
    print("3. Cập nhật thông tin sinh viên")
    print("4. Xóa sinh viên")
    print("5. Tìm kiếm sinh viên")
    print("6. Sắp xếp danh sách sinh viên")
    print("7. Thống kê điểm TB")
    print("8. Liệt kê sinh viên điểm TB cao nhất/thấp nhất")
    print("9. Phân loại học lực sinh viên")
    print("10. Thoát")

    choice = input("Chọn chức năng: ").strip()

    match choice:

        # ==========================
        # 1. HIỂN THỊ DANH SÁCH
        # ==========================
        case "1":
            if os.path.exists("data.json"):
                with open("data.json", "r", encoding="utf-8") as file:
                    students = json.load(file)

            if len(students) == 0:
                print("Danh sách sinh viên trống.")
            else:
                print(
                    f"\n{'ID':<10}{'Tên':<25}{'Toán':<8}{'Lý':<8}{'Hóa':<8}{'TB':<8}{'Xếp loại':<12}"
                )
                print("-" * 80)

                for student in students:
                    print(
                        f"{student['id']:<10}"
                        f"{student['ten']:<25}"
                        f"{student['diem_toan']:<8}"
                        f"{student['diem_ly']:<8}"
                        f"{student['diem_hoa']:<8}"
                        f"{student['diem_tb']:<8.2f}"
                        f"{student['xep_loai']:<12}"
                    )

        # ==========================
        # 2. THÊM SINH VIÊN
        # ==========================
        case "2":
            ma_sv = input("Nhập mã SV: ").strip().upper()

            duplicate = False

            for student in students:
                if student["id"] == ma_sv:
                    duplicate = True
                    break

            if duplicate:
                print("Mã sinh viên đã tồn tại.")
                continue

            ten = input("Nhập tên sinh viên: ").strip()

            try:
                diem_toan = float(input("Nhập điểm Toán: "))
                diem_ly = float(input("Nhập điểm Lý: "))
                diem_hoa = float(input("Nhập điểm Hóa: "))
            except ValueError:
                print("Điểm phải là số.")
                continue

            if (
                diem_toan < 0 or diem_toan > 10
                or diem_ly < 0 or diem_ly > 10
                or diem_hoa < 0 or diem_hoa > 10
            ):
                print("Điểm phải nằm trong khoảng 0-10.")
                continue

            diem_tb = round((diem_toan + diem_ly + diem_hoa) / 3, 2)

            if diem_tb < 5:
                xep_loai = "Yếu"
            elif diem_tb < 7:
                xep_loai = "Trung Bình"
            elif diem_tb < 8:
                xep_loai = "Khá"
            else:
                xep_loai = "Giỏi"

            students.append({
                "id": ma_sv,
                "ten": ten,
                "diem_toan": diem_toan,
                "diem_ly": diem_ly,
                "diem_hoa": diem_hoa,
                "diem_tb": diem_tb,
                "xep_loai": xep_loai
            })

            with open("data.json", "w", encoding="utf-8") as file:
                json.dump(students, file, ensure_ascii=False, indent=4)

            print("Thêm sinh viên thành công.")

        # ==========================
        # 3. CẬP NHẬT
        # ==========================
        case "3":
            ma_sv = input("Nhập mã SV cần sửa: ").strip().upper()

            found = False

            for student in students:
                if student["id"] == ma_sv:
                    found = True

                    try:
                        student["diem_toan"] = float(input("Điểm Toán mới: "))
                        student["diem_ly"] = float(input("Điểm Lý mới: "))
                        student["diem_hoa"] = float(input("Điểm Hóa mới: "))
                    except ValueError:
                        print("Điểm không hợp lệ.")
                        break

                    student["diem_tb"] = round(
                        (
                            student["diem_toan"]
                            + student["diem_ly"]
                            + student["diem_hoa"]
                        ) / 3,
                        2,
                    )

                    if student["diem_tb"] < 5:
                        student["xep_loai"] = "Yếu"
                    elif student["diem_tb"] < 7:
                        student["xep_loai"] = "Trung Bình"
                    elif student["diem_tb"] < 8:
                        student["xep_loai"] = "Khá"
                    else:
                        student["xep_loai"] = "Giỏi"

                    with open("data.json", "w", encoding="utf-8") as file:
                        json.dump(students, file, ensure_ascii=False, indent=4)

                    print("Cập nhật thành công.")
                    break

            if not found:
                print("Không tìm thấy sinh viên.")

        # ==========================
        # 4. XÓA
        # ==========================
        case "4":
            ma_sv = input("Nhập mã SV cần xóa: ").strip().upper()

            found = False

            for student in students:
                if student["id"] == ma_sv:
                    found = True

                    confirm = input(
                        "Bạn có chắc muốn xóa? (Y/N): "
                    ).strip().upper()

                    if confirm == "Y":
                        students.remove(student)

                        with open(
                            "data.json",
                            "w",
                            encoding="utf-8"
                        ) as file:
                            json.dump(
                                students,
                                file,
                                ensure_ascii=False,
                                indent=4
                            )

                        print("Xóa thành công.")
                    break

            if not found:
                print("Không tìm thấy sinh viên.")

        # ==========================
        # 5. TÌM KIẾM
        # ==========================
        case "5":
            keyword = input(
                "Nhập mã SV hoặc tên cần tìm: "
            ).strip().lower()

            found = False

            for student in students:
                if (
                    keyword in student["id"].lower()
                    or keyword in student["ten"].lower()
                ):
                    found = True
                    print(student)

            if not found:
                print("Không tìm thấy.")

        # ==========================
        # 6. SẮP XẾP
        # ==========================
        case "6":
            print("1. Điểm TB giảm dần")
            print("2. Tên A-Z")

            sub_choice = input("Chọn: ").strip()

            match sub_choice:
                case "1":
                    students.sort(
                        key=lambda x: x["diem_tb"],
                        reverse=True
                    )
                    print("Đã sắp xếp theo điểm TB giảm dần.")

                case "2":
                    students.sort(
                        key=lambda x: x["ten"]
                    )
                    print("Đã sắp xếp theo tên A-Z.")

                case _:
                    print("Lựa chọn không hợp lệ.")

        # ==========================
        # 7. THỐNG KÊ
        # ==========================
        case "7":
            gioi = 0
            kha = 0
            tb = 0
            yeu = 0

            for student in students:
                match student["xep_loai"]:
                    case "Giỏi":
                        gioi += 1
                    case "Khá":
                        kha += 1
                    case "Trung Bình":
                        tb += 1
                    case "Yếu":
                        yeu += 1

            print(f"Giỏi: {gioi}")
            print(f"Khá: {kha}")
            print(f"Trung Bình: {tb}")
            print(f"Yếu: {yeu}")

        # ==========================
        # 8. CAO NHẤT / THẤP NHẤT
        # ==========================
        case "8":
            if len(students) == 0:
                print("Danh sách trống.")
            else:
                max_tb = max(student["diem_tb"] for student in students)
                min_tb = min(student["diem_tb"] for student in students)

                print("\nSinh viên điểm cao nhất:")
                for student in students:
                    if student["diem_tb"] == max_tb:
                        print(student)

                print("\nSinh viên điểm thấp nhất:")
                for student in students:
                    if student["diem_tb"] == min_tb:
                        print(student)

        # ==========================
        # 9. PHÂN LOẠI HỌC LỰC
        # ==========================
        case "9":
            for student in students:
                print(
                    f"{student['id']} - "
                    f"{student['ten']} - "
                    f"{student['diem_tb']} - "
                    f"{student['xep_loai']}"
                )

        # ==========================
        # 10. THOÁT
        # ==========================
        case "10":
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ.")