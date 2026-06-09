countries = ["Tunisia", "Usa", "Saudi Arabia", "Morocoo", "Palestine", "Germany"]

print("time for guess game!")
print("Rules: Guess a country that is NOT in my secret list to win!")

chances = 3


for country in countries:
    user_input = input("Choose a country: ").strip()

    if user_input.lower() in [c.lower() for c in countries]:
        print(f"You guessed: {user_input}")
        chances -= 1
        print(f"You still have {chances} chances!")
    else:
        print(f"You guessed: {user_input}")
        print("You are safe")

    if chances == 0:
        print("You lose")
        break

    if user_input.replace(" ", "").isalpha():
        continue
    else:
        print("error")
        break


if chances > 0:
    print(f"You won! remaining chances: {chances} chances")
