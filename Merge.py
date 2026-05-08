with open('C1.txt', 'r') as fp:
    d1 = fp.read()
with open('C2.txt', 'r') as fp:
    d2= fp.read()

md = d1 + "\n" + d2
print("Merging files")

with open('MergedFiles.txt', 'w') as fp:
    fp.write(md)
