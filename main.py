import random
random=random.randint(1,5)
print(random)
guess=5
n=0
while n<guess:
    print("enter your guess:")
    number=int(input())
    n=n+1
    if number==random:
        print(f"right in {n} tries")
        break
    elif number>random:
        print("too high")
    elif number<random:
        print("too low")
    elif number!=random:
        print("you didn't guess it")
    elif n == guess and n!= random:
        print(f"❌ Out of guesses! The correct number was {random}.")
    else:
        print("END")
    print(f"Guesses left: {guess - n}")
    
