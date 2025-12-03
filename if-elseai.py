# Loop dari angka 1 sampai 20
# range(1, 21) artinya mulai dari 1 dan berhenti sebelum 21
for z in range(1, 21): 
    
    # Cek apakah z habis dibagi 2 (Sisa bagi adalah 0)
    if z % 2 == 0:
        print(z, "ini Genap")
    
    # Jika tidak habis dibagi 2, berarti Ganjil
    else:
        print(z, "ini Ganjil")