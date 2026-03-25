import random
rock=("""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")

paper=("""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")

cissiors=("""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")
r= rock
p=paper
c=cissiors
list= [r,p,c]
ran = random.choice(list)
x = input("Select on of the option R,P,C\n").lower()
if x == "r":
    print(ran)
    print("computer's choice")
    print(r)
    print("Your choice")
    if x== "r" and ran == rock:
        print("Draw")
    elif x=="r" and ran == paper:
        print("you loose")
    else:
        print("You win")
if x == "p":
    print(ran)
    print("computer's choice")
    print(p)
    print("Your choice")
    if x== "p" and ran == rock:
        print("You win")
    elif x=="p" and ran == cissiors:
        print("You loose")
    else:
        print("Draw")
if x == "c":
    print(ran)
    print("computer's choice")
    print(c)
    print("Your choice")
    if x== "c" and ran == rock:
        print("You loose")
    elif x=="c" and ran == cissiors:
        print("Draw")
    else:
        print("You Win")

    


