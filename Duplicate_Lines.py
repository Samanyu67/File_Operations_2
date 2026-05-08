file1 = open('Updatedfile.txt', 'w')
file2 = open('Repeatedfile.txt', 'r')

lines = set()

print("Eliminating duplicate lines")
for line in file2:
    if line.strip() not in lines:
        file1.write(line)
        lines.add(line.strip())
file1.close()
file2.close()