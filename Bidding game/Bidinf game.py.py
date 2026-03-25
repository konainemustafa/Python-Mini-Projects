#student_scores = {
    #'Harry': 88,
    #'Ron': 78,
    #'Hermione': 95,
    #'Draco': 75,
    #'Neville': 60
#}

#student_grades ={}
#for key in student_scores:
    #if student_scores[key] >= 91:
        #student_grades[key] = "outstanding"
    #elif 81 <= student_scores[key] < 91:
        #student_grades[key] = "Exceeds Expectations"
    #elif 71 <= student_scores[key] < 80:
        #student_grades[key] ="Acceptable"
    #else:
       # student_grades[key] ="Fail"
#print (student_grades)
logo = r'''
                         ___________
                         \         /
                          )_______(
                          |"""""""|_.-._,.---------.,_.-._
                          |       | | |               | | ''-.
                          |       |_| |_             _| |_..-'
                          |_______| '-' `'---------'` '-'
                          )"""""""(
                         /_________\\
                       .-------------.
                      /_______________\\
'''
print(logo)
def  highest_bidder(a):
    highest_bid = 0
    winner = ""
    for bid in a:
        bid_amount = a[bid]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner= bid
        if bid_amount == highest_bid:
            print("there is  a draw \n we will bid again")  
            i = False  
        else:
            print(f"The winner is {winner} with a bid of ${highest_bid}")
bidders = {}
i = False
while not i :
    name = input("type In Your Name:")
    bid = int(input("How Much Do you Wanna Bid:"))
    if name in bidders:
        if bid > bidders[name]:
            bidders[name] = bid
            print("your bid has been added")
        else:
            print("Your bid has been added")
    else:
        bidders[name] = bid
        print("Your bid has been added")
    k = input("Anybody else want to bid:").lower()
    if k == "yes":
        i = False
        print("\n"*10)
    elif k == "no":
        i = True
        highest_bidder(bidders)
    else:
        print("I asked is there anybody else don't you understand it you dumb bitch")
#highest_bidder = max(bidders, key=bidders.get)
#print(f"The highest bidder is {highest_bidder} with a bid of {bidders[highest_bidder]}")


