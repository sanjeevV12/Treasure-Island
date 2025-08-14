print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
# print("you are at a cross road .where you do you want to go?" "Type 'left' or 'right' ")
road_cross = input("you are at a cross road .where you do you want to go?" "Type 'left' or 'right'")
if road_cross == "left":
    road_cross1 =input('you\'ve come to a lake. '
                        'There is an island in the middle of the lake.'
                         'Type "wait" to wait for a boat.'
                        'Type "swim" to swim across.').lower()
    if road_cross1 == "wait":
         road_cross2 =input('You arrive at the island unharmed. There is a house with 3 doors.'
               'One red, one yellow and one blue. '
               'Which colour do you choose?').lower()
         if road_cross2 == "red":
             print("It's a room full of fire Game over!")
         elif road_cross2 == "yellow":
             print("congratulations you found treasure")
         elif road_cross2 == "blue":
             print("it's full of water Game over!")
    else:
        print("you got attacked by angry trout. Game over!")
       # if road_cross2 == "yellow":
       #  print("congratulation you win the game")

else:
  print("Damm you got attacked Game over!")
# #    print("Type 'wait' to wait for a boat. Type 'swim' to swim across.")
# ac_tion=input('Type \"wait" to wait for a boat. Type "swim" to swim across.')
# if ac_tion == "wait":/
#     print("You arrive at the island unharmed. There is a house with 3 doors.One red, one yellow and one blue. Which colour do you choose?")
# else:
#     print("Damm you got attacked Game over!")
# colo_r = input("")
# if colo_r =="yellow":
#     print("congratulations you found treasure, you win!")
# else:
#     print("Game over")