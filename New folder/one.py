file_name = input("Enter file name:")

file1 = open(file_name, "r")


# display and count number of  words in each line of text file
for line in file1:
    print(line, end='')
    words_in_line = len(line.split())
    print("\n")
    print("words in this line are: ",words_in_line )
    


file1.close()
