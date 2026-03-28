#Introduction of player to game
print("Ah I see you're awake")
print("Name?")
player_name=input(".")
print("Years alive?")
player_age=int(input("."))
print(f"I see {player_name}, you are {player_age} years old. What are you doing way out here?")

#Combat
player_base_damage=1
player_base_health=10
slime_health=5
slime_damage=1
print("You encounter a lowly slime")
while player_base_health > 0 and slime_health > 0:
    slime_health = slime_health - player_base_damage
    print("You attack slime, slime health:", slime_health)
    player_base_health = player_base_health - slime_damage
    print(f"You've been hit by slime, your hp is now {player_base_health}")