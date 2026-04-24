def generate_number():
        import random

        numbers = '1234567890'
        words = 'ABCDEFGHIJKLMNOPRSTUVWXYZ'
        number = ''

        for i in range(7):
            if i%2==0:
                number += words[random.randint(0,len(words)-1)]

            else:
                number += numbers[random.randint(0,len(numbers)-1)]

        number += str(random.randint(0,99))

        return number
