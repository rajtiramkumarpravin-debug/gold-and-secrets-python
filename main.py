print("Welcome to The Adventure")
character = input("What is your character name: ")
print(f"{character} is on a journey to find gold and secrets.")

deficulltiy_level = int(input("Enter your deficulltiy level: "))

gold = 100
health = 100
health_drop = 1
gold_drop = 2
secret = 15
stranger_secrets = [
    "The old key opens the cellar.",
    "A dragon sleeps under the bridge.",
    "Healing herbs grow near the river."
]
player_information = []


while True:
    answer = input("\nChoose your option talk, explore,rest or quit: ")

    if answer == "talk":
        gold = gold - (deficulltiy_level * gold_drop)
        health = health - (deficulltiy_level * health_drop)
        print(f"Your letest gold is {gold}")
        print(f"Your letest health is {health}")
        
        secret_choice = input("You want buy secret or sell: ")
        if secret_choice == "buy":
            
            if len(stranger_secrets) > 0:
                bought_secret = stranger_secrets.pop(0)
                player_information.append(bought_secret)
                gold = gold - 15
                print(f"You bought a secret: {bought_secret}")
            else:
                print("No secrets left.")
        elif secret_choice == "sell":
             if len(player_information) > 0:
                 sell_secret = player_information.pop(0)
                 stranger_secrets.append(sell_secret)
                 gold = gold + 15
               
                 print(f"You selled secret and earned gold total gold: {gold}")
             else:
                 print("You don't have to sell secret")
        else:
            print("You don't buyed or selled gold")
    elif answer == "explore":
        gold = gold + (deficulltiy_level * gold_drop)
        health = health - (deficulltiy_level * health_drop)
        print(f"Your letest gold is {gold}")
        print(f"Your letest health is {health}")
    
  
    elif answer =="rest":
        health = health + (deficulltiy_level * health_drop)
        print(f"Your letest gold is {gold}")
        print(f"Your letest health is {health}")

    elif answer =="quit":
        print("OKay meet again")
        break 

    else:    
        print("Choose valid option")

print("\nSecrets you know:")
for info in player_information:
    print("-", info)
