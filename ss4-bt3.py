bills = int(input("Nhập số lượng hóa đơn trong ca: "))
max_cost = 0
min_cost = 0
for i in range(bills):
    cost = int(input(f"Nhập giá trị hóa đơn thứ {i+1}: "))

    # gán giá trị
    if i == 0:
        min_cost = cost
        max_cost = cost

    # giá trị lớn nhất
    if cost > max_cost:
        max_cost = cost

    # giá trị nhỏ nhất
    if cost < min_cost:
        min_cost = cost

print("Kết quả kiểm toán ca Rikkei Store")
print(f"Hóa đơn có giá trị cao nhất: {max_cost} VND")
print(f"Hóa đơn có giá trị nhỏ nhất: {min_cost} VND")