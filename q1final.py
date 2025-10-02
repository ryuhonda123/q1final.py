# SMART CLOSET ()
name = input("yo, whats ur name: ")
print(f"whatsup, {name}, lets just get this over with, i gotta rank up in fortnite")

#Asks users how they feel
feeling = input("\nhow r u? ")
print(f"\n{feeling}? cool")


outfit = input("alright, u ready to pick? (yes/no): ").lower()
if outfit == "yes":
    print(f"\ncool, what styles do u wanna wear?")

elif outfit == "no":
    print(f"\nall good, idrc so just come back when u feel like it")

    outfit = input("oh hey, u ready now?: ").lower()
    if outfit == "yes":
        print(f"\nalright, just tell me which style")
    else:
        print(f"\nif you dont wanna pick, peace out. (restart system)")
else: 
    print(f"\nmy bad, i dont get what ur saying, next time say yes or no (restart code again)")



dialogue1 = input("\n")
print(f"\n{dialogue1}? hmm, im too lazy. ill just give u a list of premade outfits, choose ur style")

#Asks users gender to pick specific outfits
feeling = input("\nbefore picking, r u a male or female? ").lower()

if feeling == "male":
    print(f"\n{feeling}? alright, heres some outfits for you")
    
    outfits = input("\nso, i got some styles u can choose from, 'formal', 'casual', 'summer', 'sporty', (pick one): ")


#MALE

#FORMAL

    if outfits == "formal":
        print("\nalrighty, here are some formal styles you can choose from. 'suit and tie', 'tuxedo set' (pick one)")
        
        formal_choice = input("\nwhich one do you pick?: ").lower()
        
        if formal_choice == "suit and tie":
            print("\ngreat choice...PREPARING OUTFIT......")
        elif formal_choice == "tuxedo set":
            print("\nclassy pick....PREPARING OUTFIT......")
        else:
            print("\nthat's not on the list (restart code)")   

     

#CASUAL

    if outfits == "casual":
        print("\nalrighty, here are some casual styles you can choose from. 'hoodie jeans', 'polo shirt', (pick one): ") 

        casual_choice = input("\nwhich one do you pick?: ").lower()
        
        if casual_choice == "hoodie jeans":
            print("\ncomfy pick.....PREPARING OUTFIT.......")
        elif casual_choice == "polo shirt":
            print("\nsmart pick.....PREPARING OUTFIT.......")
        else:
            print("\nthat's not on the list (restart code)")  
 
#SUMMER
    if outfits == "summer":
        print("\nnice, to make your body cooler, here are some summer styles you can choose from. 'short sleeve', 'beach shorts' (pick one)")

        summer_choice = input("\n which outfit do you pick?: ").lower()

        if summer_choice == "short sleeve":
            print("\nnice pick, basic and light......PREPARING OUTFIT.......")
        elif summer_choice == "beach shorts":
            print("\nbreezy, good for hot weather.......PREPARING OUTFIT......")
        else:
            print("\nthat isnt in the list (restart code)")

#SPORTY
    if outfits == "sporty":
        print("\nnice, to make your body fit, here are some sporty styles you can choose from. 'tracksuit', 'sweats combo' (pick one)")

        sporty_choice = input("\n which outfit do you pick?: ").lower()

        if sporty_choice == "tracksuit":
            print("\ngood and flexible......PREPARING OUTFIT.......")
        elif sporty_choice == "sweats combo":
            print("\ncomfy and athletic.......PREPARING OUTFIT......")
        else:
            print("\nthat isnt in the list (restart code)")


#FEMALE           


#FORMAL
if feeling == "female":
    print(f"\n{feeling}? alright, heres some outfits for you")

    outfits = input("\nso, i got some styles u can choose from, 'formal', 'casual', 'summer', 'sporty' (pick one): ")

    if outfits == "formal":
        print(f"\nalrighty, here are some formal styles you can choose from. 'ball gown', 'silk dress' (pick one)")

        formal_choice1 = input("which one do u pick?")
        if formal_choice1 == "ball gown":
            print("fancy choice.....PREPARING OUTFIT......")
        elif formal_choice1 == "silk dress":
            print('beautiful pick....PREPARING OUTFIT.......')
        else:
            print("not on the list, restart code")

#CASUAL
    if outfits == "casual":
        print("\nhere are some casual styles you can choose from: 'casual dress', 'denim skirt' (pick one)")

        casual_choice = input("\nwhich one do you pick?: ").lower()
        
        if casual_choice == "casual dress":
            print("\beautiful pick.....PREPARING OUTFIT.....")
        elif casual_choice == "denim skirt":
            print("\nclassic pick.....PREPARING OUTFIT.....")
        else:
            print("\nthat's not on the list (restart code)")

#SUMMER 
    if outfits == "summer":
        print("\ngood pick for hot weather, here are some summer styles you can choose from, 'sundress', 'crop top' (pick one)")

        summer_choice = input("\nwhich outfits do you pick?: ").lower()

        if summer_choice == "sun dress":
            print("\nbeautiful and light, nice pick...........PREPARING OUTFIT......")
        elif summer_choice == "crop top":
            print("\ngood for the heat......PREPARING OUTFIT.......")
        else:
            print("\nthat's not on the list (restart code)")
#SPORTY
    if outfits == "sporty":
        print("\ngood pick for training, here are some sporty styles you can choose from, 'yoga set', 'jogger set' (pick one)")

        sporty_choice = input("\nwhich outfits do you pick?: ").lower()

        if sporty_choice == "yoga set":
            print("\nflexible and stylish, nice pick...........PREPARING OUTFIT......")
        elif sporty_choice == "crop top":
            print("\ncomfy and sporty......PREPARING OUTFIT.......")
        else:
            print("\nthat's not on the list (restart code)")


#user data
outfit_list = [
    "suit and tie", "tuxedo set",
    "hoodie jeans", "polo shirt",
    "short sleeve", "beach shorts",
    "tracksuit", "sweats combo", 
    "ball gown", "silk dress",
    "casual dress", "denim skirt",
    "sundress", "crop top",
    "yoga set", "jogger set"         ]

outfit_list.append("PAJAMAS")
print(f"\nokay...one more thing that i added to my outfits, u gotta wear {outfit_list[-1]}, they are soo comfy")

outfit_list.remove("crop top")
print(f"\ni removed an outfit that isn't school appropiate....SPH probably wouldn't allow crop tops")

print(f"\ndont worry, ill give u a list of all my outfits so next time you can remember.")
print(outfit_list)

ending = input("\nahhh...im tired, if you didn't pick an outfit, restart code, any last words?: ")
print(f"\n'{ending}'...what a quote by {name}. Ill remember this and put it in my ROM......'system shutdown'")


   








