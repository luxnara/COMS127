#Yaren Congara                                                    2-20-2026
#Lab4
#This program lets the user go through a short interactive story using if statements.



def main():
    print("Welcome to the Adventure Story!")
    print("By: Yaren Congara")
    
    print("You are in a forest with three paths.")
    choice1 = input("Do you want to go left, right, or forward?: ").lower()
    
    if choice1 == "left":
        print("You find a river and swim across safely!")
    if choice1 == "right":
        print("You see a mountain and enjoy a beautiful view!")
    if choice1 == "forward":
        print("You find a hidden treasure chest!")
    if choice1 not in ["left", "right", "forward"]:
        print("You wander around confused and leave the forest.")
    if True:
        print("The adventure has ended. Thanks for playing!")

if __name__ == "__main__":
    main()