'''file = open('Python_2.txt','r')
#print(file.readline())
#print(file.readline())
for x in file:
    print(x)
file.close()'''

'''file = open("Python_2.txt","a")
file.write("VS Code can be annoying")
file.close()'''

file1 = open('Python_2.txt',
             'r')
file2 = open('Python_1.txt',
             'w')

for line in file1.readlines():
    if not(line.startswith('Coding')):
        print(line)
        file2.write(line)


file2.close()
file1.close()
