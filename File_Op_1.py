with open('Codingal.txt', 'w') as file:
    file.write("Welcome to Codingal")
file.close()

with open('Codingal.txt', 'r') as file:
    number = file.readlines()
    print("All the words in the given files")
    for i in number:
        word = i.split()
        print(word)
file.close()