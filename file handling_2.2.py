file1 = open('Python_2.txt','r')
file2 = open('Python_1.txt','w')

cont = file1.readlines()
type(cont)
for i in range(1,len(cont)+1):
    if(i %2!= 0 ):
        file2.write(cont[i-1])
    else:
        pass

file2.close()

file2 = open('Python_1.txt' , 'r')

cont1 = file2.read()

print(cont1)

file1.close()
file2.close()
