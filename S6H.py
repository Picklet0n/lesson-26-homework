import random

print("")
passLength = int(random.randint(6,10))
numberX = int(random.randint(1,5))

password = []
passwordX = []
list = ['q','w','e','r','t','y','u','i','o','p','a','s','d','f','g','h','j','k','l','z','x','c','v','b','n','m']
upper = [item.upper() for item in list]
numbers = [1,2,3,4,5,6,7,8,9,0]
upperX = ['upper','lower']

def letters():
    count = 0
    while count < passLength:
        upperY = random.choice(upperX)
        if upperY == 'upper':
            i = random.choice(upper)
            if i.isdigit():
                pass
            else:
                password.append(i)
        else:
            i = random.choice(list)
            password.append(i)
        count += 1
        i = 0

for l in range(numberX):
        l = random.choice(numbers)
        password.append(l)

letters()
print("Your strong password is" ,*password,)
print("")