import random as rand

user_name = input("Please Enter Your Name: ")
name = user_name.title()

while True:
    user = 0
    bot = 0

    print("\nFirst to 5 points wins!")

    while True:
        bot_choice = rand.choice(["Rock", "Paper", "Scissor"])
        user_choice = input("\nPlease Enter Your Move: ").title()

        if user_choice not in ["Rock", "Paper", "Scissor"]:
            print("Invalid Move! Choose Rock, Paper or Scissor.")
            continue

        # If User Throws Rock
        if user_choice == "Rock" and bot_choice == "Rock":
            print("\nChoices Made:")
            print(name, user_choice)
            print("Bot", bot_choice)
            print("Round Draw!!")

        elif user_choice == "Rock" and bot_choice == "Scissor":
            print("\nChoices Made:")
            print(name, user_choice)
            print("Bot", bot_choice)
            print(name, "Wins!!")
            user += 1

        elif user_choice == "Rock" and bot_choice == "Paper":
            print("\nChoices Made:")
            print(name, user_choice)
            print("Bot", bot_choice)
            print("Bot Wins!!")
            bot += 1

        # If User Throws Paper
        elif user_choice == "Paper" and bot_choice == "Paper":
            print("\nChoices Made:")
            print(name, user_choice)
            print("Bot", bot_choice)
            print("Round Draw!!")

        elif user_choice == "Paper" and bot_choice == "Rock":
            print("\nChoices Made:")
            print(name, user_choice)
            print("Bot", bot_choice)
            print(name, "Wins!!")
            user += 1

        elif user_choice == "Paper" and bot_choice == "Scissor":
            print("\nChoices Made:")
            print(name, user_choice)
            print("Bot", bot_choice)
            print("Bot Wins!!")
            bot += 1

        # If User Throws Scissor
        elif user_choice == "Scissor" and bot_choice == "Scissor":
            print("\nChoices Made:")
            print(name, user_choice)
            print("Bot", bot_choice)
            print("Round Draw!!")

        elif user_choice == "Scissor" and bot_choice == "Paper":
            print("\nChoices Made:")
            print(name, user_choice)
            print("Bot", bot_choice)
            print(name, "Wins!!")
            user += 1

        elif user_choice == "Scissor" and bot_choice == "Rock":
            print("\nChoices Made:")
            print(name, user_choice)
            print("Bot", bot_choice)
            print("Bot Wins!!")
            bot += 1

        print("\nScore:")
        print(name, "=", user)
        print("Bot =", bot)

        if user == 5:
            print("\n", name, "Wins The Game!!")
            break

        elif bot == 5:
            print("\nBot Wins The Game!!")
            break

    play_again = input("\nDo You Want To Play Another Game? (Yes/No): ")

    if play_again.title() == "No":
        print("Thanks For Playing!")
        break

    elif play_again.title() not in ["Yes", "No"]:
        print("Invalid Choice")
        break

print("\n ~Code By Neev Jain")
