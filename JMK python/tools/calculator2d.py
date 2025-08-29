import main
def mulai():
    print('Ini adalah kalkulator bangun datar sederhana.')
    print('Kamu bisa menghitung luas dan keliling dari berbagai bangun datar seperti:')
    print('1. Persegi')
    print('2. Persegi Panjang')
    print('3. Segitiga')
    print('4. Lingkaran')
    print('5. Trapesium')
    print('6. Jajar Genjang')
    print('7. Belah Ketupat')
    print('8. Layang-layang\n')
    print('Silakan pilih bangun datar (1-8)')
    print('Ketik "exit" untuk keluar dari kalkulator.\n')
    
    while True:
        try:
            pilihan = input('Masukkan pilihan (1-8): ')
            if pilihan.lower() == 'exit':
                print('Terima kasih telah menggunakan kalkulator bangun datar. Sampai jumpa!\n')
                main.menu()
            elif pilihan == '1':
                sisi = float(input('Masukkan panjang sisi persegi: '))
                luas = sisi ** 2
                keliling = 4 * sisi
                print(f'Luas Persegi: {luas}, Keliling Persegi: {keliling}\n')
            elif pilihan == '2':
                panjang = float(input('Masukkan panjang persegi panjang: '))
                lebar = float(input('Masukkan lebar persegi panjang: '))
                luas = panjang * lebar
                keliling = 2 * (panjang + lebar)
                print(f'Luas Persegi Panjang: {luas}, Keliling Persegi Panjang: {keliling}\n')
            elif pilihan == '3':
                alas = float(input('Masukkan panjang alas segitiga: '))
                tinggi = float(input('Masukkan tinggi segitiga: '))
                sisi_miring = float(input('Masukkan panjang sisi miring segitiga: '))
                luas = 0.5 * alas * tinggi
                keliling = alas + tinggi + sisi_miring
                print(f'Luas Segitiga: {luas}, Keliling Segitiga: {keliling}\n')
            elif pilihan == '4':
                jari_jari = float(input('Masukkan jari-jari lingkaran: '))
                luas = 3.14 * (jari_jari ** 2)
                keliling = 2 * 3.14 * jari_jari
                print(f'Luas Lingkaran: {luas}, Keliling Lingkaran: {keliling}\n')
            elif pilihan == '5':
                a = float(input('Masukkan panjang sisi atas trapesium: '))
                b = float(input('Masukkan panjang sisi bawah trapesium: '))
                tinggi = float(input('Masukkan tinggi trapesium: '))
                luas = 0.5 * (a + b) * tinggi
                keliling = a + b + 2 * ((abs(a - b) ** 2 + tinggi ** 2) ** 0.5)
                print(f'Luas Trapesium: {luas}, Keliling Trapesium: {keliling}\n')
            elif pilihan == '6':
                alas = float(input('Masukkan panjang alas jajar genjang: '))
                tinggi = float(input('Masukkan tinggi jajar genjang: '))
                sisi_miring = float(input('Masukkan panjang sisi miring jajar genjang: '))
                luas = alas * tinggi
                keliling = 2 * (alas + sisi_miring)
                print(f'Luas Jajar Genjang: {luas}, Keliling Jajar Genjang: {keliling}\n')
            elif pilihan == '7':
                diagonal1 = float(input('Masukkan panjang diagonal pertama belah ketupat: '))
                diagonal2 = float(input('Masukkan panjang diagonal kedua belah ketupat: '))
                sisi = float(input('Masukkan panjang sisi belah ketupat: '))
                luas = 0.5 * diagonal1 * diagonal2
                keliling = 4 * sisi
                print(f'Luas Belah Ketupat: {luas}, Keliling Belah Ketupat: {keliling}\n')
            elif pilihan == '8':
                diagonal1 = float(input('Masukkan panjang diagonal pertama layang-layang: '))
                diagonal2 = float(input('Masukkan panjang diagonal kedua layang-layang: '))
                sisi1 = float(input('Masukkan panjang sisi pertama layang-layang: '))
                sisi2 = float(input('Masukkan panjang sisi kedua layang-layang: '))
                luas = 0.5 * diagonal1 * diagonal2
                keliling = 2 * (sisi1 + sisi2)
                print(f'Luas Layang-Layang: {luas}, Keliling Layang-Layang: {keliling}\n')
            else:
                print('Pilihan tidak valid. Silakan pilih antara 1-8 atau ketik "exit" untuk keluar.\n')
        except ValueError as e:
            print(f'Terjadi kesalahan: {e}. Silakan coba lagi.\n')

if __name__ == "__main__":
    mulai()
# This code is a simple calculator for 2D shapes, allowing users to calculate area and perimeter of various shapes.