#Number Guessing Game

import random
print("!!!!!!Welcome to Our Number Guessing Game 1.0 !!!!!!")
print("Main 1 se 100 ke bich ek No.Soch rhi hu...")
print("Tere pass 7 Attempts hai.Let's Start!\n")

Secret_No=random.randint(1,100)
Attempts=0
Max_Attempts=7

while Attempts<Max_Attempts:
    try:
        Guess=int(input(f"Attempt{Attempts+1}:Apna Guess Dal- "))
        Attempts+=1

        if Guess<Secret_No:
            print("Too Low!Thoda Bda No.Soch\n")
        elif Guess>Secret_No:
            print("Too High!Thoda Chota No.Soch\n")
        else:
            print(f"Correct!Congratulations.......You Won!!!!!!!! \nTune{Attempts}Attemptsme Number Guess kar Liya")
            print(f"Secret No.tha:{Secret_No}")
            break
    except ValueError:
        print("Bhai,No.daal,Text Nahi\n")
        Attempts-=1
else:
    print(f"Game Over!7 Attempts Khatam \nSorry,You Lost")
    print(f"Secret No.tha: {Secret_No}")
    print("Next time pakka jitegi")

print("\n Thanks for Playing Payal") 
