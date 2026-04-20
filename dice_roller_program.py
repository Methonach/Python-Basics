import random 

# print("\u25CF \u250C \u2500 \u2510\u2502 \u2514 \u2518" ) 
# ● ┌ ─ ┐│ └ ┘


"┌───────────────┐" 
"│               │"
"│               │"
"└───────────────┘"

dice_art = {
    1:(
     "┌───────────────┐\n"
     "│               │\n"
     "│       ●       │\n"
     "│               │\n"
     "└───────────────┘"),
    2:(
     "┌───────────────┐\n"
     "│               │\n"
     "│   ●           │\n"
     "│           ●   │\n"
     "└───────────────┘"),
    3:(
     "┌───────────────┐\n"
     "│               │\n"
     "│   ●       ●   │\n"
     "│       ●       │\n"
     "└───────────────┘"),
    4:(
     "┌───────────────┐\n"
     "│               │\n"
     "│   ●       ●   │\n"
     "│   ●       ●   │\n"
     "└───────────────┘"),
    5:(
     "┌───────────────┐\n"
     "│               │\n"
     "│   ●       ●   │\n"
     "│   ●   ●   ●   │\n"
     "└───────────────┘"),  
    6:(
     "┌───────────────┐\n"
     "│               │\n"
     "│   ●   ●   ●   │\n"
     "│   ●   ●   ●   │\n"
     "└───────────────┘")

}

dice = [] 
total = 0 
num_of_dice = int(input("How many dice do you want to roll? ")) 

for die in range(num_of_dice):
    dice.append(random.randint(1, 6))

# for die in range(num_of_dice):
#     for line in dice_art.get(dice[die]):
#         print(line)

for line in range(5):
    for die in dice: 
        print(dice_art.get(die)[line], end=" ") 

for die in dice:
    total += die
print(f"total: {total}")  





