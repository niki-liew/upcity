import random
import time
import ctypes
import os
from os import system

system("title " + "UpCity v0.1")

global won, lost, wins, loses

won = False
lost = False

wins = 0
loses = 0

global money, population, electricity

money = 0
population = 0
electricity = 1000

global wheat_farming, fish_farming, mushroom_farming
global bread_making, fish_filleting, stew_making
global wood_cutting, metal_mining, uranium_mining
global table_making, chair_making, knife_making, gun_making
global normal_generator, advanced_generator, uranium_powered_generator
global normal_soldier, advanced_soldier, ultimate_soldier, knife, gun
global land, waste
global waste_burner, waste_destroyer

global wheat, fish, mushroom, wood, metal, uranium
global bread, fillet_fish, stew, table, chair

#does not need electricity

wheat_farming = 0
fish_farming = 0
mushroom_farming = 0

wheat = 0
fish = 0
mushroom = 0

#needs electricity

bread_making = 0
fish_filleting = 0
stew_making = 0

bread = 0
fillet_fish = 0
stew = 0

#needs electricity

wood_cutting = 0
metal_mining = 0
uranium_mining = 0

wood = 0
metal = 0
uranium = 0

#needs electricity

table_making = 0
chair_making = 0

table = 0
chair = 0

#produces electricity

normal_generator = 0
advanced_generator = 0
uranium_powered_generator = 0

#military

normal_soldier = 0
advanced_soldier = 0
ultimate_soldier = 0

knife_making = 0
gun_making = 0

knife = 0
gun = 0

#land

land = 0
waste = 0

#waste removers

waste_burner = 0
waste_destroyer = 0

def clear():

  os.system("cls")

def main_menu():

  global wins, loses
  global money, population, electricity

  clear()

  print(" _   _           ____ _ _")
  print(" | | | |_ __  / ___(_) |")
  print("  | | | | '_ \| |   | | __| | | |")
  print("   | |_| | |_) | |___| | |_| |_| |")
  print("     \___/| .__/ \____|_|\__|\__, |")
  print("           |_|                |___/")

  print("By Niki Liew")

  print("Wins = " + str(wins))
  print("Loses = " + str(loses))

  print("[1] random start")
  print("[2] choose start")

  user_input = input("[] ")

  if user_input == "1":

    money = random.randint(10,1000)
    population = random.randint(0, 100)

    game()

  elif user_input == "2":

    clear()

    print("[1] Easy Mode")
    print("[2] Average Mode")
    print("[3] Hard Mode")
    print("[4] Extremely Hard Mode")
    print("[5] Impossible Mode")
    print("[6] Cheaters Paradise")

    user_input = input("[] ")

    if user_input == "1":

      money = 1000
      population = 1000
      electricity = 1500

      game()

    elif user_input == "2":

      money = 800
      population = 100
      electricity = 1000

      game()

    elif user_input == "3":

      money = 250
      population = 200
      electricity = 800

      game()

    elif user_input == "4":

      money = 100
      population = 100
      electricity = 500

      game()

    elif user_input == "5":

      money = 5
      population = 600
      electricity = 10

      game()

    elif user_input == "6":

      money = 100000
      population = 1
      electricity = 100000

      game()



    clear()

    print("Instructions")

    print("Instructions(SAMPLE TEXT)")

    input("[] ")

    main_menu()

  elif user_input == "never gonna give you up":

    ctypes.windll.user32.MessageBoxW(None, u"Never gonna give you up, never gonna let you down", u"Error", 16)
    ctypes.windll.user32.MessageBoxW(None, u"Okay, I pull up", u"Error", 16)
    ctypes.windll.user32.MessageBoxW(None, u"Goodbye", u"Error", 16)
    quit()

  else:

    main_menu()

def game():

  global won, lost
  global money, population, electricity
  global wheat_farming, fish_farming, mushroom_farming
  global bread_making, fish_filleting, stew_making
  global wood_cutting, metal_mining, uranium_mining
  global table_making, chair_making, knife_making, gun_making
  global normal_generator, advanced_generator, uranium_powered_generator
  global normal_soldier, advanced_soldier, ultimate_soldier, knife, gun
  global land, waste
  global waste_burner, waste_destroyer

  global wheat, fish, mushroom, wood, metal, uranium

  #money increase does not need electricity

  if wheat_farming > 0:

    money += (wheat_farming * 1)
    wheat += (wheat_farming * 1)

  if fish_farming > 0:

    money += (fish_farming * 1)
    fish += (fish_farming * 1)

  if mushroom_farming > 0:

    money += (mushroom_farming * 1)
    mushroom += (mushroom_farming * 1)

  #money increase needs electricity, bread...

  if electricity > 14:

    if wheat > 0:
      
      if bread_making > 0:

        money += (bread_making * 3)
        electricity -= (bread_making * 15)
        wheat -= (bread_making * 1)
        bread += (bread_making * 1)

  if electricity > 14:

    if fish > 0:
      
      if fish_filleting > 0:

        money += (fish_filleting * 3)
        electricity -= (fish_filleting * 15)
        fish -= (fish_filleting * 1)
        fillet_fish += 1

  if electricity > 14:

    if mushroom > 0:
      
      if stew_making > 0:

        money += (stew_making * 3)
        electricity -= (stew_making * 15)
        mushroom -= (stew_making * 1)
        stew += (stew_making * 1)

  #wood...

  if electricity > 24:

    if wood_cutting > 0:

      money += (wood_cutting * 10)
      electricity -= (wood_cutting * 25)
      wood += (wood_cutting * 3)

  if electricity > 24:

    if metal_mining > 0:

      money += (metal_mining * 10)
      electricity -= (metal_mining * 25)
      metal += (metal_mining * 3)

  if electricity > 24:

    if uranium_mining > 0:

      money += (uranium_mining * 10)
      electricity -= (uranium_mining * 25)
      uranium += (uranium_mining * 0.5)

  #table...

  if electricity > 39:

    if wood > 1:
      
      if table_making > 0:

        money += (table_making * 30)
        electricity -= (table_making * 40)
        wood -= (table_making * 2)
        table += (table_making * 1)

  if electricity > 39:

    if wood > 1:
      
      if chair_making > 0:

        money += (chair_making * 30)
        electricity -= (chair_making * 40)
        wood -= (chair_making * 2)
        chair += (chair_making * 1)

  #knife...

  if electricity > 39:

    if metal > 1:
      
      if knife_making > 0:

        money += (knife_making * 30)
        knife += (knife_making * 1)
        metal -= (knife_making * 2)

  if electricity > 39:

    if metal > 1 and wood > 2:
      
      if gun_making > 0:

        money += (gun_making * 30)
        gun += (gun_making * 1)
        metal -= (gun_making * 2)
        wood -= (gun_making * 3)

  #generators!!!

  if normal_generator > 0:

    electricity += (normal_generator * 100)
    electricity -= (normal_generator * 10)
    waste += (normal_generator * 10)

  if advanced_generator > 0:

    electricity += (advanced_generator * 150)
    electricity -= (advanced_generator * 30)
    waste += (advanced_generator * 30)

  if uranium > 9:
    
    if uranium_powered_generator > 0:

      electricity += (uranium_powered_generator * 900)
      electricity -= (uranium_powered_generator * 5)
      waste += (uranium_powered_generator * 100)
      uranium -= (uranium_powered_generator * 10)
  
  #waste

  if waste_burner > 0 and electricity > 29:

    if wood > 9:

      waste = 0
      electricity -= (waste_burner * 30)
      wood -= (waste_burner * 10)
      waste += (waste_burner * 10)

  if waste_destroyer > 0 and electricity > 999:

    if uranium > 99:

      waste = 0
      electricity -= (waste_destroyer * 1000)
      uranium -= (waste_destroyer * 100)

  #population increase decrease conditions

  if money < 900:

    population -= random.randint(1, 2)

  elif money > 2000:

    population += random.randint(1, 3)

  elif money > 3000:

    population += random.randint(10, 20)

  elif money > 6000:

    population == random.randint(100, 115)

  facilities_number = wheat_farming + fish_farming + mushroom_farming + bread_making + fish_filleting + stew_making + wood_cutting + metal_mining + uranium_mining + table_making + chair_making + knife_making + gun_making 

  population += facilities_number // 5

  if waste > 10:

    population -= waste // 3

  #win lose conditions
   
  if population < 0:

    lose()

  if won != True:
    
    if population > 9999:
  
      win()

  #terrorist attack

  terrorist_attack_chance = random.randint(1,50)

  if terrorist_attack_chance == 1:

    terrorist_attack()

  clear()

  print("Money       = " + str(money))
  print("Population  = " + str(population))
  print("Electricity = " + str(electricity))
  print("Land        = " + str(land))
  print("Waste       = " + str(waste))

  print("[1] store")
  print("[2] inventory")
  print("[3] military")
  print("[4] demolish")
  print("[q] quit")
  print("[m] main menu")

  user_input = input("[] ")

  if user_input == "1":

    clear()

    print("[1]  wheat farming             Cost = 5 money                                 Produces = 1 money 1 wheat")
    print("[2]  fish farming              Cost = 5 money                                 Produces = 1 money 1 fish")
    print("[3]  mushroom farming          Cost = 5 money                                 Produces = 1 money 1 mushroom")
    print()
    print("[4]  bread making              Cost = 15 money 15 electricity 1 wheat         Produces = 3 money 1 bread")
    print("[5]  fish filleting            Cost = 15 money 15 electricity 1 fish          Produces = 3 money 1 fillet fish")
    print("[6]  stew making               Cost = 15 money 15 electricity 1 mushroom      Produces = 3 money 1 stew")
    print()
    print("[7]  wood cutting              Cost = 25 money 25 electricity                 Produces = 10 money 3 wood")
    print("[8]  metal mining              Cost = 25 money 25 electricity                 Produces = 10 money 3 metal")
    print("[9]  uranium mining            Cost = 25 money 25 electricity                 Produces = 10 money 0.5 uranium")
    print()
    print("[10] table making              Cost = 40 money 40 electricity 2 wood          Produces = 30 money 1 table")
    print("[11] chair making              Cost = 40 money 40 electricity 2 wood          Produces = 30 money 1 chair")
    print()
    print("[12] knife making              Cost = 40 money 2 metal                        Produces = 1 defense 1 knife")
    print("[13] gun making                Cost = 100 money 3 wood 2 metal                Produces = 1 defense 1 gun")
    print()
    print("[14] normal generator          Cost = 250 money 10 electricity                Produces = 100 electricity 10 waste")
    print("[15] advanced generator        Cost = 250 money 30 electricity                Produces = 150 electricity 30 waste")
    print("[16] uranium powered generator Cost = 250 money 5 electricity 10 uranium      Produces = 900 electricity 100 waste")
    print()
    print("[17] normal soldier            Cost = 1050 money                              Produces = 1 defense")
    print("[18] advanced soldier          Cost = 1500 money                              Produces = 3 defense")
    print("[19] ultimate soldier          Cost = 2000 money                              Produces = 5 defense")
    print()
    print("[20] land                      Cost = 2000 money                              Produces = 1 land")
    print()
    print("[21] waste burner              Cost = 400 money 30 electricity 10 wood        Produces = clears all waste 10 waste")
    print("[22] waste destroyer           Cost = 3000 money 1000 electricity 100 uranium Produces = clears all waste")

    user_input = input("[] ")

    if user_input == "1":

      if money < 5:

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 5
        wheat_farming += 1

        game()

    elif user_input == "2":

      if money < 5:

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 5
        fish_farming += 1

        game()

    elif user_input == "3":

      if money < 5:

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 5
        mushroom_farming += 1

        game()

    elif user_input == "4":

      if money < 15:

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 15
        bread_making += 1

        game()

    elif user_input == "5":

      if money < 15 :

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 15
        fish_filleting += 1

        game()
      
    elif user_input == "6":

      if money < 15 :

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 15
        stew_making += 1

        game()
      
    elif user_input == "7":

      if money < 25 :

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 25
        wood_cutting += 1

        game()
      
    elif user_input == "8":

      if money < 25 :

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 25
        metal_mining += 1

        game()
      
    elif user_input == "9":

      if money < 25 :

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 25
        uranium_mining += 1

        game()
      
    elif user_input == "10":

      if money < 40 :

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 40
        table_making += 1

        game()
      
    elif user_input == "11":

      if money < 40 :

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 40
        chair_making += 1

        game()
      
    elif user_input == "12":

      if money < 40 :

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 40
        knife_making += 1

        game()
      
    elif user_input == "13":

      if money < 100 :

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 100
        gun_making += 1

        game()
      
    elif user_input == "14":

      if money < 250 :

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 250
        normal_generator += 1

        game()
      
    elif user_input == "15":

      if money < 250 :

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 250
        advanced_generator += 1

        game()
      
    elif user_input == "16":

      if money < 250 :

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 250
        uranium_powered_generator += 1

        game()
      
    elif user_input == "17":

      if money < 1050 :

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 1050
        normal_soldier += 1

        game()
      
    elif user_input == "18":

      if money < 1500 :

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 1500
        advanced_soldier += 1

        game()
      
    elif user_input == "19":

      if money < 2000 :

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 2000
        ultimate_soldier += 1

        game()
      
    elif user_input == "20":

      if money < 2000:

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 2000
        land += 1

    elif user_input == "21":

      if money < 400:

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 400
        waste_burner += 1

    elif user_input == "21":

      if money < 3000:

        clear()

        print("You do not have enough money to purchase this item")

        input("[] ")

        game()

      else:

        money -= 3000
        waste_destroyer += 1

    else:

      game()

  elif user_input == "2":

    clear()

    print("wheat farming             = " + str(wheat_farming))
    print("fish farming              = " + str(fish_farming))
    print("mushroom farming          = " + str(mushroom_farming))
    print()
    print("bread making              = " + str(bread_making))
    print("fish filleting            = " + str(fish_filleting))
    print("stew making               = " + str(stew_making))
    print()
    print("wood cutting              = " + str(wood_cutting))
    print("metal mining              = " + str(metal_mining))
    print("uranium mining            = " + str(uranium_mining))
    print()
    print("table making              = " + str(table_making))
    print("chair making              = " + str(chair_making))
    print()
    print("knife making              = " + str(knife_making))
    print("gun making                = " + str(gun_making))
    print()
    print("normal generator          = " + str(normal_generator))
    print("advanced generator        = " + str(advanced_generator))
    print("uranium powered generator = " + str(uranium_powered_generator))
    print()
    print("land                      = " + str(land))
    print()
    print("waste burner              = " + str(waste_burner))
    print("waste destroyer           = " + str(waste_destroyer))
    print()
    print("wheat    = " + str(wheat))
    print("fish     = " + str(fish))
    print("mushroom = " + str(mushroom))
    print("wood     = " + str(wood))
    print("metal    = " + str(metal))
    print("uranium  = " + str(uranium))

    input("[] ")

    game()

  elif user_input == "3":

    clear()

    print("normal soldier   = " + str(normal_soldier))
    print("advanced soldier = " + str(advanced_soldier))
    print("ultimate soldier = " + str(ultimate_soldier))
    print()
    print("kinfe            = " + str(knife))
    print("gun              = " + str(gun))

    input("[] ")

    game()

  elif user_input == "4":

    clear()

    print("[1]  wheat farming             = " + str(wheat_farming))
    print("[2]  fish farming              = " + str(fish_farming))
    print("[3]  mushroom farming          = " + str(mushroom_farming))
    print()
    print("[4]  bread making              = " + str(bread_making))
    print("[5]  fish filleting            = " + str(fish_filleting))
    print("[6]  stew making               = " + str(stew_making))
    print()
    print("[7]  wood cutting              = " + str(wood_cutting))
    print("[8]  metal mining              = " + str(metal_mining))
    print("[9]  uranium mining            = " + str(uranium_mining))
    print()
    print("[10] table making              = " + str(table_making))
    print("[11] chair making              = " + str(chair_making))
    print()
    print("[12] knife making              = " + str(knife_making))
    print("[13] gun making                = " + str(gun_making))
    print()
    print("[14] normal generator          = " + str(normal_generator))
    print("[15] advanced generator        = " + str(advanced_generator))
    print("[16] uranium powered generator = " + str(uranium_powered_generator))

    user_input = input("[] ")

    if user_input == "1":

      if wheat_farming > 0:

        wheat_farming -= 1
        game()

      else:

        print("You do not have any of this item")
        input("[] ")
        game()

    elif user_input == "2":

      if fish_farming > 0:

        fish_farming -= 1
        game()

      else:

        print("You do not have any of this item")
        input("[] ")
        game()

    elif user_input == "3":

      if mushroom_farming > 0:

        mushroom_farming -= 1
        game()

      else:

        print("You do not have any of this item")
        input("[] ")
        game()

    elif user_input == "4":

      if bread_making > 0:

        bread_making -= 1
        game()

      else:

        print("You do not have any of this item")
        input("[] ")
        game()

    elif user_input == "5":

      if fish_filleting > 0:

        fish_filleting -= 1
        game()

      else:

        print("You do not have any of this item")
        input("[] ")
        game()

    elif user_input == "6":

      if stew_making > 0:

        stew_making -= 1
        game()

      else:

        print("You do not have any of this item")
        input("[] ")
        game()

    elif user_input == "7":

      if wood_cutting > 0:

        wood_cutting -= 1
        game()

      else:

        print("You do not have any of this item")
        input("[] ")
        game()

    elif user_input == "8":

      if metal_mining > 0:

        metal_mining -= 1
        game()

      else:

        print("You do not have any of this item")
        input("[] ")
        game()

    elif user_input == "9":

      if uranium_mining > 0:

        uranium_mining -= 1
        game()

      else:

        print("You do not have any of this item")
        input("[] ")
        game()

    elif user_input == "10":

      if table_making > 0:

        table_making -= 1
        game()

      else:

        print("You do not have any of this item")
        input("[] ")
        game()

    elif user_input == "11":

      if chair_making > 0:

        chair_making -= 1
        game()

      else:

        print("You do not have any of this item")
        input("[] ")
        game()

    elif user_input == "12":

      if knife_making > 0:

        knife_making -= 1
        game()

      else:

        print("You do not have any of this item")
        input("[] ")
        game()

    elif user_input == "13":

      if gun_making > 0:

        gun_making -= 1
        game()

      else:

        print("You do not have any of this item")
        input("[] ")
        game()

    elif user_input == "14":

      if normal_generator > 0:

        normal_generator -= 1
        game()

      else:

        print("You do not have any of this item")
        input("[] ")
        game()

    elif user_input == "15":

      if advanced_generator > 0:

        advanced_generator -= 1
        game()

      else:

        print("You do not have any of this item")
        input("[] ")
        game()

    elif user_input == "16":

      if uranium_powered_generator > 0:

        uranium_powered_generator -= 1
        game()

      else:

        print("You do not have any of this item")
        input("[] ")
        game()

    else:

      game()

  elif user_input == "q":

    quit()

  elif user_input == "m":

    main_menu()

  elif user_input == "never gonna give you up":

    ctypes.windll.user32.MessageBoxW(None, u"Never gonna give you up, never gonna let you down", u"Error", 16)
    ctypes.windll.user32.MessageBoxW(None, u"Okay, I pull up", u"Error", 16)
    ctypes.windll.user32.MessageBoxW(None, u"Goodbye", u"Error", 16)
    quit()

  else:

    game()

def terrorist_attack():

  clear()

  global money, population, electricity
  global normal_soldier, advanced_soldier, ultimate_soldier, knife, gun

  soldiers_number = (normal_soldier * 1) + (advanced_soldier * 3) + (ultimate_soldier * 5) + knife + gun
  terrorists_number = random.randint((soldiers_number // 3), (soldiers_number + 1))

  knife = 0
  gun = 0

  if soldiers_number > terrorists_number:

    print("Your City has been attacked by terrorists")
    print("You had more soldiers than them however, and managed to defeat them")

    time.sleep(5)

    input("[] ")

    game()

  elif soldiers_number < terrorists_number:

    print("Your City has been attacked by terrorists")
    print("You had less soldiers than them however, and they managed to =")
    print()
    print("Steal " + str(money // 2) + " money")
    print("Kill " + str(population // 2) + " people")

    money = money // 2
    population = population // 2

    time.sleep(5)

    input("[] ")

    game()

def win():

  global money, population, electricity

  money = 0
  population = 0
  electricity = 1000

  global wheat_farming, fish_farming, mushroom_farming
  global bread_making, fish_filleting, stew_making
  global wood_cutting, metal_mining, uranium_mining
  global table_making, chair_making, knife_making, gun_making
  global normal_generator, advanced_generator, uranium_powered_generator
  global normal_soldier, advanced_soldier, ultimate_soldier, knife, gun
  global land, waste
  global waste_burner, waste_destroyer

  global wheat, fish, mushroom, wood, metal, uranium

  #does not need electricity

  wheat_farming = 0
  fish_farming = 0
  mushroom_farming = 0

  wheat = 0
  fish = 0
  mushroom = 0

  #needs electricity

  bread_making = 0
  fish_filleting = 0
  stew_making = 0

  #needs electricity

  wood_cutting = 0
  metal_mining = 0
  uranium_mining = 0

  wood = 0
  metal = 0
  uranium = 0

  #needs electricity

  table_making = 0
  chair_making = 0

  #produces electricity

  normal_generator = 0
  advanced_generator = 0
  uranium_powered_generator = 0

  #military

  normal_soldier = 0
  advanced_soldier = 0
  ultimate_soldier = 0

  knife_making = 0
  gun_making = 0

  knife = 0
  gun = 0

  #land

  land = 0
  waste = 0

  #waste removers

  waste_burner = 0
  waste_destroyer = 0

  global won, lost, wins, loses

  wins += 1

  clear()

  print("You win")

  time.sleep(5)

  input("[] ")

  game()

def lose():

  global money, population, electricity

  money = 0
  population = 0
  electricity = 1000

  global wheat_farming, fish_farming, mushroom_farming
  global bread_making, fish_filleting, stew_making
  global wood_cutting, metal_mining, uranium_mining
  global table_making, chair_making, knife_making, gun_making
  global normal_generator, advanced_generator, uranium_powered_generator
  global normal_soldier, advanced_soldier, ultimate_soldier, knife, gun
  global land, waste
  global waste_burner, waste_destroyer

  global wheat, fish, mushroom, wood, metal, uranium

  #does not need electricity

  wheat_farming = 0
  fish_farming = 0
  mushroom_farming = 0

  wheat = 0
  fish = 0
  mushroom = 0

  #needs electricity

  bread_making = 0
  fish_filleting = 0
  stew_making = 0

  #needs electricity

  wood_cutting = 0
  metal_mining = 0
  uranium_mining = 0

  wood = 0
  metal = 0
  uranium = 0

  #needs electricity

  table_making = 0
  chair_making = 0

  #produces electricity

  normal_generator = 0
  advanced_generator = 0
  uranium_powered_generator = 0

  #military

  normal_soldier = 0
  advanced_soldier = 0
  ultimate_soldier = 0

  knife_making = 0
  gun_making = 0

  knife = 0
  gun = 0

  #land

  land = 0
  waste = 0

  #waste removers

  waste_burner = 0
  waste_destroyer = 0

  global won, lost, wins, loses

  loses += 1

  clear()

  print("You lose")

  time.sleep(5)

  input("[] ")

  game()

main_menu()
