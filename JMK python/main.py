
# File: main.py
from lib import welcome_message, exit_program
from games import rusdi
from tools import calculator, calculator2d
def menu():
    user_option = int(input("Choose an option:\n1. Game Rusdi\n2. Calculator\n3. Kalkulator Bangun Datar\n4. Exit\nSilahkan pilih: "))
    print()
    if user_option == 1:
        rusdi.mulai_game()
    elif user_option == 2:
        calculator.mulai()
    elif user_option == 3:
        calculator2d.mulai()
    elif user_option == 4:
        exit_program()
    else:
        print("Invalid option. Please try again.")
        menu()
def main():
    welcome_message()
    menu()


if __name__ == "__main__":
    main()
