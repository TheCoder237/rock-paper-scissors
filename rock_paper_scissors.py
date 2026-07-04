import random
RED = '\033[31m'
DEFAULT = '\033[0m'

choices = {
  "r": ("Rock", "🪨"),
  "p": ("Paper", "📄"),
  "s": ("Scissors", "✂️")
}

print("ROCK 🪨, PAPER 📄, SCISSORS ✂️ ")
print("-" * 30)

while True:
  print("R - Rock")
  print("P - Paper")
  print("S - Scissors")
  
  player = input("Choose: ").lower().strip()
  
  if player not in choices:
    print(RED,"please enter r, p, or s",DEFAULT)
    continue
  
  computer = random.choice(list(choices.keys()))
  
  result =""
  message = ""

  if player == computer:
    result = "🤝 It's a TIE"
  elif (
    (player == "r" and computer == "s") or
    (player == "p" and computer == "r") or
    (player == "s" and computer == "p") 
  ):
    result = "🎉 WINNER 🎉"
  else:
    result = "💻 You LOSE! 💻 Hehehehe"


  if {"p", "r"} == {player, computer}:
      message = ("📄 beats 🪨")
  
  elif {"r", "s"} == {player, computer}:
    message = "🪨 beats ✂️"
      
  elif {"s", "p"} == {player, computer}:
      message = ("✂️ beats 📄")

  else:
      message = f"{choices[player][1]} = {choices[computer][1]}"
  
  print("\nRESULTS")
  print("-" * 30)
  print(f"You:      {choices[player][1]} {choices[player][0]}") 
  print(f"Computer: {choices[computer][1]} {choices[computer][0]}") 
  print("-" * 30)
  print(result)
  print(message)

  exit = input("Again? ").lower()

  if exit in ['n', 'no']:
    print("Thanks for playing")
    break 
  elif exit in ['y','yes']:
    continue
  else:
    print ("I am assuming that means yes")
