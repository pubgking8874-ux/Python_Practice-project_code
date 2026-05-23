import random
die1=random.randint(1,6)
die2=random.randint(1,6)

while True:
   play = input("Roll the dice 🎲 (y/n):").lower()
   if play == 'y':
      print(f'🎲({die1},{die2})')
   elif play == 'n':
      print("Thanks for playing !")
      break
   else:
      print("Invalid choice")
 