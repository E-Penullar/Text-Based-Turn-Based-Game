"""
For loop (5 times?)
randomly chosen enemies from 10 possible encounters
Player’s health (consistent variable) and attack is shown
Player can either attack or heal
Heal is always consistent, attack is random
If player dies, program is ended
Enemy’s health is shown
Health depends on the enemy
Enemies cannot heal
Attack is not shown until called, attack depends on the enemy
If enemy dies, continues to next enemy
Once last enemy dies, player wins the game
Add timer??
Add score??
"""

"""
Enemy name, health, damage
"""

import random

current_level = 1

death_num = 0

global Points
Points = 0

Player_Stats = ["Player_Name", 50]

Enemy_List = [["Hollow Armor", 20, 3], 
              ["Weird Goblin", 5, 1], 
              ["Forest Troll", 20, 5],
              ["Crystal Serpent", 15, 4],
              ["Dramatic Vampire", 20, 4],
              ["Large Bug", 15, 1],
              ["Cancerous Rodent", 1, 0],
              ["Scary Ghost", 10, 3],
              ["Meanacing Dik-dik", 10, 2],
              ["Tall Robot", 15, 2]]






def enemy_encounter():

  num = random.randint(0, len(Enemy_List)-1)
  global current_enemy
  
  current_enemy = Enemy_List[num].copy()
  """
  current_enemy = Enemy_List[2].copy()
  """
  print("----------------------------------")
  print("You climb one level.")
  global current_level
  print("Current Level: " + str(current_level))
  print("")
  print("")
  print("A " + current_enemy[0] + " has appeared!")
  print("")
  while True:
    if current_player[1] <= 0:
      print(current_player[0] + " has no more health.")
      break
    print(current_player[0] + " has " + str(current_player[1]) + " health.")
    print("What will you do?")
    print("attack    heal")
    print("")
    while True:
      global choice
      choice = input()
      print("")
      
      if choice == "attack" or choice == "heal":
        break

      elif choice != "attack" or choice != "heal":
        print("Please type 'attack' or 'heal.'")
        print("")
      
        
    
    print("")
    atk_or_hp(choice)
    if current_enemy[1] > 0:
      print("The " + current_enemy[0] + " has " + str(current_enemy[1]) + " health left.")
      enemy_attack(current_enemy[0], current_enemy[2])
    elif current_enemy[1] <= 0:
      global Points
      print("The " + current_enemy[0] + " has no more health.")
      print("The " + current_enemy[0] + " has died.")
      Points += 10
      current_level = current_level + 1
      break


def atk_or_hp(choice):
  if choice == "attack":
    print("You attacked the " + current_enemy[0] + ".")
    attack = random.randint(1, 5)
    print("You did " + str(attack) + " damage.")
    current_enemy[1] = current_enemy[1] - attack

    if current_enemy[1] > 0:
      return current_enemy[1]
    elif current_enemy[1] <= 0:
      return current_enemy[1]

  elif choice == "heal":
    print("You healed yourself.")
    heal = random.randint(5,10)
    print("You healed " + str(heal) + " health.")
    current_player[1] = min((current_player)[1] + heal, 50)
    print("You have " + str(current_player[1]) + " health.")
    print("")
    return current_player[1]

  
"""
  elif choice == not "heal" or "attack":
    print("miss input    try again")
    """

def enemy_attack(foe, damage):
  print("")
  print("The " + foe + " attacks.")
  current_player[1] = current_player[1] - damage
  print("")
  return Player_Stats[1]


def restart():
  print(current_player[0] + " has died.")
  global death_num
  death_num += 1
  print("")
  print("Try Again?")
  print("y    n")
  print("")
  try_again = input()
  if try_again == "y":
    current_level = 1
    battle()
  elif try_again == "n":
    print("")
    print("---------------------------")
    print("")
    print("Thanks for playing!")



def battle():
  global current_player
  current_player = Player_Stats.copy()
  if difficulty == "Easy":

    enemies = 3
  elif difficulty == "Medium":

    enemies = 5
  elif difficulty == "Hard":

    enemies = 10
  if difficulty == "Easy" or "Medium" or "Hard":
    for i in range(enemies):
      enemy_encounter()
      if current_player[1] <= 0:
        break

  elif difficulty == "Unlimited":
    while True:
      enemy_encounter()
      if current_player[1] <= 0:
        break
  
  if current_player[1] <= 0:
    restart()


    

"""
boss round??

big boss = [name, health, attack]
big_boss = random.randint(0, 20)
if big_boss%2 = 0:
  encounter_boss()
elif big_boss%2 = 1:
  pass

def encounter_boss():
  boss_stats = [Big Boss, 50, random.randint(5, 10)]
"""

"""
player name, player health, player heal
"""
print("Please type your name.")
Player_Stats[0] = input(str())

print("")
print("Select your difficulty.")
print("Easy    Medium    Hard    Unlimited")
print("")



while True:
  global difficulty
  difficulty = input(str())
  if difficulty == "Easy":
    enemy_num = "Three"
    break
  elif difficulty == "Medium":
    enemy_num = "Five"
    break
  elif difficulty == "Hard":
    enemy_num = "Ten"
    break
  elif difficulty == "Unlimited":
    enemy_num = "Unlimited"
    break
  elif difficulty != "Easy" or difficulty != "Medium" or difficulty != "Hard":
    print("Please retype your difficulty.")
    print("")


print("")
print("You're name is " + Player_Stats[0] + "!")
print("You're an adventurer on a journey, seeking a mysterious treasure.")
print("At the top of a tower lies the treasure you seek, but it's gaurded behind dangerous adversaries.")


  

print(enemy_num + " enemies stand in your way, can you defeat them all?")
print("")

print("")
battle()

if current_player[1] > 0:
  print("")
  print("---------------------------")
  print("")
  print("Congratulations, " + Player_Stats[0] + ", you have defeated all the enemies!")
  print("You've reached the top of the tower, and the treasure is yours!")
  print("Thanks for playing!")

  print("")
  print("")
  print("PLAYER END-GAME STATS")
  print("Player Name: " + Player_Stats[0])
  print("Player Health: " + str(current_player[1]))
  print("Player Deaths: " + str(death_num))




"""
score system??
S : Health = 45-50, attacks = 10
A : Health = 40-44
B : Health = 35-39
C : Health = 30-34
D : Health = 0-29
"""

"""
difficulty????
easy = 5 enemies
medium = 10 enemies
hard = 15 enemies
"""