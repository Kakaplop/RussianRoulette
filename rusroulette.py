#!/usr/bin/env python3
from random import randint

#VARIABLES
alive = True #Player life status (True/False)
score = 0 #Player score
old_bullet = 0 #Old bullet location for reroll calculation
old_chamber = 0 #Old chamber for reroll calculation
bullet = 0 #Bullet location (1-6)
chamber = 0 #Current chamber (1-6)
available = 3 #Available rerolls (Any amount as desired)
first_round = True #Ensures no rerolls are used at start of a round (True/False)
start = True #Ensures the welcome message is only sent once (True/False)
running = True #Backbone,
redirect = None #Decides where the player is sent. (Leaderboard,Quit, or Play)

def leaderboard(): #WIP
    print("Unfinished code")
    #Code to load a json file, leaderboard.json
def menu(start, redirect): #FINISHED
    if start == True:
        redirect = input("Welcome to Russian Roulette. Would you like to view the (L)eaderboard, (Q)uit or (P)lay?").lower().strip()
        start = False
    elif start == False:
       redirect = input("Would you like to view the (L)eaderboard, (Q)uit or (P)lay?").lower().strip()
    return start,redirect
def handle_menu(redirect,running): #LEADERBOARD WIP
    if redirect in ("l", "leaderboard"):
        leaderboard()
    elif redirect in ("q", "quit"):
        print("Bye")
        running = False
    elif redirect in ("p", "play"):
        game(bullet,chamber,available,first_round,alive,score)
    else:
        print("Please pick a valid choice.")
    return running
def roll(bullet, chamber, available, first_round): #FINISHED
    if first_round == True:
        bullet = randint(1,6)
        chamber = 1
        first_round = False
        print("You get 3 rerolls.")
    elif available > 0:
        old_bullet = bullet
        old_chamber = chamber
        calc = old_bullet - old_chamber
        bullet = randint(1,6)
        chamber = 1
        available -= 1
        print(f"The next round was {calc} rounds away. {available} rerolls left.")
    else:
        print("No rerolls left.")
    return bullet,chamber,available,first_round
def shoot(bullet, chamber, alive, score): #JSON WRITE FOR LEADERBOARD WIP
    if bullet == chamber:
        print(f"You're dead. You survived {score} trigger pulls.")
        #username = input(f"You're dead. You survived {score} trigger pulls. Enter your username for the leaderboard: ")
        #player = {
        #    "Username": username,
        #    "Score": score
        #}
        #print(player)
        # Code to append player stats to Leaderboard
        chamber = 1
        alive = False
    else:
        print("You live")
        chamber += 1
        score += 1
    return chamber, alive, score
def game(bullet, chamber, available, first_round, alive, score): #FINISHED
    bullet, chamber, available, first_round = roll(bullet, chamber, available, first_round)
    while alive:
        choice = input("Roll or shoot? ").lower().strip()
        if choice == "s":
            chamber, alive, score = shoot(bullet, chamber, alive, score)
        elif choice == "r":
            bullet, chamber, available, first_round = roll(bullet, chamber, available, first_round)
        else:
            print("s or r.")

while running:
    start, redirect = menu(start,redirect)
    running = handle_menu(redirect,running)
