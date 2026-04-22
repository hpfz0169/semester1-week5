# Task: Open a file and calculate the total number of lines, words, and characters.

# Instructions:
# - get the file name from the user
# - Read the file contents.
# - Count how many lines, words, and characters are in the file.
# - Print out the totals for each.

filename = input("Enter file name: ")

lines = 0
words = 0
characters = 0

with open(filename, "r") as infile:
    for line in infile:
        lines += 1
        words += len(line.split())
        characters += len(line)

print(f"Lines: {lines}\nWords: {words}\nCharacters: {characters}")




