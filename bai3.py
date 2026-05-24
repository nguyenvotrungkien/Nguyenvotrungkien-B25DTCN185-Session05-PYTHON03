# phân tích in và output 
# input sẽ nhập số lượng phòng học và số hàng ghế số ghế mỗi hàng em gán 3 cái đều là số nguyên int
# output in ra sơ đồ chỗ ngồi bằng dấu * và thông báo lỗi dữ liệu khi nhập không hợp lệ thông báo bỏ qua phòng cùng vowis thông báo phòng quá lớn
# đề xuất gảii pháp
# dùng vòng lặp for để duyệt từng phòng học dùng vòng lặp lồng nhau để in sơ đồ dấu *
# dùng if elif else để kiểm tra edge cases dùng break để dừng chương trình khi phòng quá lớn
# dùng continue để bỏ qua phòng không hợp lệ
room_count = int(input("nhập số lượng phòng học cần kiểm tra: "))
# kiểm tra số lượng phòng hợp lệ
if room_count <= 0:
    print("số lượng phòng học không hợp lệ")
else:
    # duyệt từng phòng học
    for room in range(1, room_count + 1):
        print(f"===== phòng học {room} =====")
        row_count = int(input("nhập số hàng ghế: "))
        seat_count = int(input("nhập số ghế trên mỗi hàng: "))
        if row_count <= 0 or seat_count <= 0:
            print("dữ liệu phòng học không hợp lệ bỏ qua phòng này")
            continue
        if row_count > 10 or seat_count > 10:
            print("phòng quá lớn dừng nhập dữ liệu")
            break
        print("===== sơ đồ chỗ ngồi =====")
        for row in range(row_count):
            for seat in range(seat_count):
                print("*", end="")
            print()