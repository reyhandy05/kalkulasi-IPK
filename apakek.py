def ubah_ke_bobot(nilai):
    if nilai >= 85:
        return 4
    elif nilai >= 75:
        return 3
    elif nilai >= 65:
        return 2
    elif nilai >= 50:
        return 1
    else:
        return 0


while True:
    nama = input("Nama siswa: ").strip()
    if nama.isalpha() or " " in nama:
        break
    print("Error: Nama harus berupa huruf/teks, tidak boleh angka!")

while True:
    try:
        jumlah_semester = int(input("Jumlah semester: "))
        if jumlah_semester > 0:
            break
        print("Error: Jumlah semester harus lebih dari 0!")
    except ValueError:
        print("Error: Input semester harus berupa angka!")


def input_nilai(matpel):
    while True:
        try:
            val = int(input(f"Nilai {matpel}: "))
            if 0 <= val <= 100:
                return val
            print("Error: Nilai harus antara 0 - 100!")
        except ValueError:
            print("Error: Nilai harus berupa angka!")


daftar_ips = []

for smt in range(1, jumlah_semester + 1):
    print(f"\n SEMESTER {smt} ")
    tkj = input_nilai("TKJ")
    rpl = input_nilai("RPL")
    kka = input_nilai("KKA")
    soft = input_nilai("Softskill")

    b_tkj = ubah_ke_bobot(tkj)
    b_rpl = ubah_ke_bobot(rpl)
    b_kka = ubah_ke_bobot(kka)
    b_soft = ubah_ke_bobot(soft)

    ips = (b_tkj + b_rpl + b_kka + b_soft) / 4
    daftar_ips.append(ips)

    print(f"IPS Semester {smt}: {ips:.2f}")

ipk = sum(daftar_ips) / len(daftar_ips)

print("\n==============================")
print("Nama Siswa :", nama)
print("IPK Akhir  :", round(ipk, 2))

if ipk == 4:
    print("Status: Super Jenius!")
elif ipk >= 3:
    print("Status: Lulus")
elif ipk >= 2:
    print("Status: Lulus Secara Bersyarat")
else:
    print("Status: Gak Lulus")