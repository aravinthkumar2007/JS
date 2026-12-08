file=open('workout','w')
file.write('deva')
file.close()

file=open('workout','r')
print(file.read())
file.close()

try:
    file = open("example.txt", "x")
    file.write("Hello, Python!")
    file.close()
    print("File created successfully.")
except FileExistsError:
    print("File already exists.")
    
