scores = []

for x in input().split():
    scores.append(int(x))

scores.sort()

print("Nilai urut :", scores)
print("Tertinggi :", max(scores))
print("Terendah :", min(scores))
print("Rata-rata : {:.2f}".format(sum(scores) / len(scores)))