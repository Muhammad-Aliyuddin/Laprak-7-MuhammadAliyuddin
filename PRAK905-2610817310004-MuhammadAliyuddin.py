stock = {}

n = int(input())

for i in range(n):
    item_name, quantity = input().split()
    stock[item_name] = int(quantity)

m = int(input())

for i in range(m):
    item_name, sold_quantity = input().split()
    sold_quantity = int(sold_quantity)

    if item_name not in stock:
        print("Barang", item_name, "tidak ada")
    elif stock[item_name] < sold_quantity:
        print("Stok", item_name, "tidak cukup")
    else:
        stock[item_name] = stock[item_name] - sold_quantity
        print("Terjual", item_name, sold_quantity, ", sisa", stock[item_name])

print("Stok akhir :", stock)