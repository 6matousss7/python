import random
word_list = ["frajer", "učenec", "flákač"]
chosen_word = random.choice(word_list)
print(chosen_word)
guess = input("Hádej písmeno").lower()

for letter in chosen_word:
    if letter == guess:
        print("správně")
    else:
        print("špatně")





print(chosen_word)