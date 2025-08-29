import main
def mulai():
    print("Selamat datang di kalkulator sederhana!")
    print("Ketik 'exit' untuk keluar dari kalkulator.\n")
    print("Contoh ekspresi yang bisa dimasukkan:")
    print("1. 2 + 2")
    print("2. 5 * 3")
    print("3. 10 / 2")
    print('4. 4 // 2 hasilnya 2 (floor division atau pembagian bulat)')
    print("5. 8 - 4")
    print('6. 2 ** 3 (pangkat)')
    print("7. 10 % 3 hasilnya 1 (modulus atau sisa bagi)")
    print("8. 3 + 5 * 2 - 8 / 4 (kombinasi operasi), gunakan tanda kurung untuk mengubah urutan operasi jika diperlukan.\n")
    print("Silakan masukkan ekspresi matematika yang ingin dihitung.\n")

    while True:
        try:
            expression = input("Masukkan ekspresi matematika: ")
            if expression.lower() == 'exit':
                print("Terima kasih telah menggunakan kalkulator. Sampai jumpa!\n")
                main.menu()

            # Evaluasi ekspresi matematika
            result = eval(expression)
            if isinstance(result, (int, float)):
                formatted = f"{result:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
                print(f"Hasil: {formatted}\n")
            else:
                print(f"Hasil: {result}\n")
        except Exception as e:
            print(f"Terjadi kesalahan: {e}. Silakan coba lagi.\n")

if __name__ == "__main__":
    mulai()