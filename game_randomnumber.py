from random import randint
from time import sleep

print("Угадай число")
print("Есть три попытки что бы угадать загаданное число от 1-10")
print("Что бы выйти из игры, напишите в поле выбора числа слово EXIT(в любом регистре)")

exit_check = False

while exit_check == False:
    random_number = randint(1, 10)
    print("Число загадывается")
    for _ in range(3):
        print(".")
        sleep(0.5)
        print("..")
        sleep(0.5)
        print("...")
        sleep(0.5)
    print("Число загадано! Угадывайте")
    count_try = 3
    while count_try != 0: 
        number = input("Введите предполагаймое число: ")
        if number.lower() == "exit":
            exit_check = True
            break
        elif number.lower() == "cheat":
            print(random_number)
        else:
            try:
                number = int(number)
                if number == random_number: 
                    print("Поздравляю вы угадали!")
                    input("Нажмите Enter что бы продолжить ")
                    break
                elif number != random_number:
                    print(f"Вы не угадали, у вас осталось {count_try-1} попыток")
                    count_try -= 1
                if count_try == 0:
                    print("Вы проиграли ):")
                    input("Нажмите Enter что бы продолжить ")
            except ValueError:
                print("Введено не число!")
        
