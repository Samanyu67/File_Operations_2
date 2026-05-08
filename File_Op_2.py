File1 = open('Codingal1.txt', 'x')
File1.close()

import os
print("Checking records for file...")
if os.path.exists("Codingal2.txt"):
    os.remove("Codingal2.txt")
else:
    print("The file you are looking for does not exist")

file2 = open('Codingal3.txt', 'w') 
file2.write("Hello, I am penguin")
file2.close()

os.remove("Codingal1.txt")

os.rmdir('Codingalmerge')