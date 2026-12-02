import random;
var1 = 15;
var2 = 5;
var3 = 20;

variables=[var1, var2, var3]
secret_number = random.choice(variables);
score = 0;

print("Numbers are set! Try to gess.")

try:
    user_guess = int(input("Guess a number:"))
    if user_guess == secret_number:
        score += 1
        print(f"You're a winner! Your score is {score}")
    else:
         print(f"Wrong answer. The correct number is {secret_number}")
except ValueError:
    print("Please enter a valid number.")    