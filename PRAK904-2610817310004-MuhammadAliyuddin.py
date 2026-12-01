stock = {}

n = int(input())

for i in range(n):
    item_name, quantity = input().split()
    stock[item_name] = int(quantity)

search_item = input()

for item_name in stock:
    print(item_name, ":", stock[item_name])

if search_item in stock:
    print("Stok", search_item, "saat ini :", stock[search_item])
else:
    print("Barang", search_item, "tidak ada di gudang")