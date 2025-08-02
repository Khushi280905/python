"""
work flow of project
1- input from user(rock,paper,scissor)
2- computer choice(randomly choose)
3- result print 

cases of the rock paper scissor for tie and win 
"""

import random
item_list= ['rock', 'paper', 'scissor']
userchoice= input("enter your move (rock, paper, scissor)- ")
computer= random.choice(item_list)

#f is used for operatable variable further
print(f"user choice = {userchoice} , computer choice = {computer}")

if userchoice == computer:
    print("same choice= match tie")
    
elif userchoice =="rock":
    if computer=="paper":
        print("paper covers rock = computer win")
    else:
        print("rock smashes scissor = you win")
        
elif userchoice=="paper":
    if computer=="scissor":
        print("scissor cuts paper = computer win")
    else:
        print("paper covers rock = you win")
        
elif userchoice=="scissor":
    if computer=="paper":
        print("scissor cuts paper = you win")
    else:
        print("rocksmashes scissor = computer win")