import socket
from time import sleep

PC_NAME = socket.gethostname()

def welcome_message():
    style = '*' * (len(PC_NAME) + 8)
    print(style)
    print(f'*** {PC_NAME} ***')
    print(style)

def exit_program():
    print("Exiting the program. Goodbye!")
    sleep(1)
    print('3')
    sleep(1)
    print('2')
    sleep(1)
    print('1')
    sleep(1)
    print('Thanks for using this program!')
    exit()

if __name__ == "__main__":
    welcome_message()
    exit_program()