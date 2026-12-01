shopping_list = [item.strip() for item in input().split(",")]
new_item = input().strip()
bought_item = input().strip()

shopping_list.append(new_item)

if bought_item in shopping_list:
    shopping_list.remove(bought_item)
else:
    print(bought_item, "tidak ada di daftar")

print("Daftar belanja :", shopping_list)
print("Jumlah barang :", len(shopping_list))