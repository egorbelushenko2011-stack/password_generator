from random import choice
alphabet='+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890'
lenght = int(input('вводи длинну пароля: '))
password = ''
while lenght < 8:
    print("Пароль не может быть короче 8 символов.")
    lenght = int(input('вводи длинну пароля: '))
for i in range(lenght):
    password += choice(alphabet)
print(password)

