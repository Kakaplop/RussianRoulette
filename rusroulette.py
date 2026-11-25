#!/usr/bin/env python3
from random import randint

alive = True
score = 0
bullet = 0
chamber = 0
available = 3
start = True


def roll(bullet, chamber, available, start):
    if start == True:
        bullet = randint(1,6)
        chamber = 1
        start = False
        print("You get 3 rerolls.")
        return bullet,chamber,available,start
    elif available > 0:
        bullet = randint(1,6)
        chamber = 1
        available -= 1
        print(f"Rerolled, {available} rerolls left.")
        return bullet,chamber,available,start
    else:
        print("No rerolls left.")
        return bullet,chamber,available,start
def shoot(bullet, chamber, alive, score):
    if bullet == chamber:
        print(f"You're dead. You survived {score} trigger pulls.")
        #username = input(f"You're dead. You survived {score} trigger pulls. Enter your username for the leaderboard: ")
        #player = {
        #    "Username": username,
        #    "Score": score
        #}
        #print(player)
        chamber = 1
        alive = False
    else:
        print("You live")
        chamber += 1
        score += 1
    return chamber, alive, score

bullet, chamber, available, start = roll(bullet, chamber, available, start)
while alive:
    move = input("Roll or shoot? ").lower().strip()
    if move == "s":
        chamber, alive, score = shoot(bullet, chamber, alive, score)
    elif move == "r":
        bullet, chamber, available, start = roll(bullet, chamber, available, start)
    else:
        print("s or r.")
