filename="example.txt"
with open(filename,'r') as file:
    lines=file.readlines()
for line in lines:
    print(line.strip())