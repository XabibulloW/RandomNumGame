import random

inp = int(input('Enter a random number. (1-10): '))
num = random.randint(1, 10)

if inp == num:
    print(f'Congratulation you are right the number was {num}')
else:
    print('Please try again :(')

