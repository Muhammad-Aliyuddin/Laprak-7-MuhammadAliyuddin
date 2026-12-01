cities = []

n = int(input())

for i in range(n):
    city_name, latitude, longitude = input().split()

    city_data = (city_name, float(latitude), float(longitude))
    cities.append(city_data)

for city_name, latitude, longitude in cities:
    print(f"{city_name} : lintang {latitude}, bujur {longitude}")

print("Tujuan pertama :", cities[0])