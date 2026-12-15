phrase = input("Write text: ")
words = phrase.split()

phrase_checked = []

with open("wordlist.txt") as f:
    wordlist = set(f.read().split())

for word in words:
    if word.lower() in wordlist:
        phrase_checked.append(word)
    else:
        phrase_checked.append(f"*{word}*")

print(" ".join(phrase_checked))
