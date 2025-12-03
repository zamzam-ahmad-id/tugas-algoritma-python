#Soal 5 – For + If Else (Jumlah Bilangan Positif & Negatif)
#Diberikan list berikut:
#angka = [3, -1, 7, -4, 0, 9, -2]
#Buat program untuk menghitung:
#Berapa banyak angka positif
#Berapa banyak angka negatif
#Abaikan nilai 0

angka = [3, -1, 7, -4, 0, 9, -2]
angka_positif = (3, 7, 9)
angka_negatif = (-1, -4, -2)
kosong = (0) 
print ("-----Hitung Berapa angka Positif dan Negatifnya------ ")
print (angka)

for z in angka, angka_positif, angka_negatif  :
    if z == angka_positif :
        print("ada 3 angka positif")
for z in angka, angka_positif, angka_negatif  :
    if z == angka_negatif :
        print("ada 3 angka negatif")
        break


angka = [3, -1, 7, -4, 0, 9, -2]
jumlah_positif = 0
jumlah_negatif = 0
print("-----Hitung Berapa angka Positif dan Negatifnya------")
print(angka)
for z in angka:
    if z > 0 :
        jumlah_positif += 1       
    elif z < 0 :
        jumlah_negatif += 1    
print("Ono", jumlah_positif, "angka positif")
print("Ono", jumlah_negatif, "angka negatif")







