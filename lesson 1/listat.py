studentat = ["Ylli","Yllic","Trimi","Eldoni","Suela","rudina","Dua"]

print(studentat)
print(studentat[0])
print(studentat[6])

studentat.reverse()


studentat.append("Bb")
studentat.insert(5,"Mm")
print(studentat.count("Mm"))
studentat.remove("Dua")
print(studentat)

lista2 =studentat.copy()
lista2.clear()
print(lista2)

print("Ylli eshte ne pozicionin e :", studentat.index("Ylli"))

print(studentat)