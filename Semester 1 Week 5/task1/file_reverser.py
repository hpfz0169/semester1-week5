# Task: Reverse the text on each line of a file and save it to a new file.

# Instructions:
# - get the file name from the user
# - Open the original file and read each line.
# - Reverse the text of each line word by word -> 'hello my name is george' -> 'george is name my hello'
# - Write the reversed lines into a new file - the output file name should be the input filename + _reverse.txt
# for example: 'story.txt' -> 'story.txt_reverse.txt'

filename = input("Enter file name: ")

with open(filename, "r") as infile:
    with open(filename + "_reverse.txt", "w") as outfile:
        for line in infile:
          words = line.split()
          words.reverse()
          reversed = " ".join(words)
          outfile.write(reversed + "\n")