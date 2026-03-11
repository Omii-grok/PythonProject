import random
import string

# create symbols
symbols = list(string.ascii_letters)
print(symbols)

size = 5   # card size

# create cards
card1 = [0] * size
card2 = [0] * size

# random position for common symbol
pos1 = random.randint(0, size-1)
pos2 = random.randint(0, size-1)

# choose common symbol
common = random.choice(symbols)
symbols.remove(common)

# place common symbol
card1[pos1] = common
card2[pos2] = common

# fill remaining positions
for i in range(size):

    if card1[i] == 0:
        sym1 = random.choice(symbols)
        symbols.remove(sym1)
        card1[i] = sym1

    if card2[i] == 0:
        sym2 = random.choice(symbols)
        symbols.remove(sym2)
        card2[i] = sym2

# show cards
print("Card 1:", card1)
print("Card 2:", card2)

# player guess
guess = input("Spot the common symbol: ")

if guess == common:
    print("Correct! 🎉")
else:
    print("Wrong! The correct symbol was:", common)