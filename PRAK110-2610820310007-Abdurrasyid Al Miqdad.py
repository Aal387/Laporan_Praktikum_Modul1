alas = 5
tinggi = 12

sisi_a = tinggi
sisi_b = (alas ** 2 + tinggi ** 2) ** 0.5
sisi_c = alas

keliling = sisi_a + sisi_b + sisi_c
luas = 0.5 * alas * tinggi

print("Diketahui :")
print("Alas = %d cm" % alas)
print("Tinggi = %d cm" % tinggi)

print("\nJawab :")
print("Sisi A = %d cm" % sisi_a)
print("Sisi B = %d cm" % sisi_b)
print("Sisi C = %d cm" % sisi_c)
print("Keliling = %d cm" % keliling)
print("Luas = %d cm^2" % luas)
