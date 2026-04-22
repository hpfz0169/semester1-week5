# Task: Create an exact copy of a file by reading its content and writing it to a new file.


# Instructions:
# - get the file name from the user
# - Open the original file and read its content.
# - Create a new file, and write the same content into it - the output file should be the input file name + _copy.txt
# e.g. story.txt -> story.txt_copy.txt

# Tip: Consider which file modes will let you read and write text data.

filename = input("Enter file name: ")

with open(filename, "r") as infile:
    content = infile.read()

with open (filename + "_copy.txt", "w") as outfile:
    outfile.write(content)

