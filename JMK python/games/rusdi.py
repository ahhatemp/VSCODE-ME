import random
import main

def mulai_game():
    print("Selamat datang di permainan 'Mas Rusdi di Goa'!")
    print("Tebak dimana Mas Rusdi berada di antara 4 goa yang tersedia.")
    print("Mas Rusdi akan bersembunyi di salah satu goa, dan kamu harus menebaknya!")
    print("Jika tebakanmu benar, kamu menang! Jika salah, coba lagi.\n")
    print("Sebelum mulai, mari kita kenalan dulu!")

    usernama = input("Masukkan nama kamu, dawg: ")
    while usernama == "":
        usernama = input("Masukkan nama kamu dulu, dawg: ")
    else:
        usernama = usernama.strip().title()

    while True:
        Mas_Rusdi_posisi = random.randint(1, 4)
        Bentuk_goa = '(_)'
        goa_kosong = [Bentuk_goa] * 4
        goa = goa_kosong.copy()
        goa[Mas_Rusdi_posisi - 1] = 'Mas_Rusdi'
        goa_kosong = ' '.join(goa_kosong)
        goa = ' '.join(goa)

        print(f"Halo, selamat datang {usernama}\n Tengok goa ini! \n {goa_kosong}")

        while True:
            try:
                pilihan_dawg = int(input("MENURUT YOU, DIMANA MAS RUSDI BERADA???\n(1, 2, 3, or 4) "))
            except ValueError:
                print("ITU BUKAN ANGKA, DAWG! MASUKKAN ANGKA 1 SAMPAI 4!\n")
                continue

            if 1 <= pilihan_dawg <= 4:
                if pilihan_dawg == Mas_Rusdi_posisi:
                    print("DAYUM YOU'RE RIGHT!!!")
                    print(f"Mas Rusdi berada di goa nomor {Mas_Rusdi_posisi}.\n {goa}")
                    break
                else:
                    print("NAH YOU WRONG DAWG!!! COBA LAGI!\n")
            else:
                print("Pilihan harus antara 1 sampai 4, DAWG!\n")

        while True:
            play_again = input("MAU MAIN LAGI? (y/n) ").lower()
            if play_again == 'n':
                print("OK, SEE YOU NEXT TIME, DAWG! TERIMA KASIH SUDAH BERMAIN!\n")
                main.menu()
                
            elif play_again == 'y':
                print("OK, SILAHKAN MULAI LAGI!\n")
                break  # keluar dari loop validasi, balik ke awal permainan
            else:
                print("PILIHANNYA CUMA 'y' ATAU 'n', DAWG!\n")

if __name__ == "__main__":
    mulai_game()