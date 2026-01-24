# a means append i.e if there is no file then it will create new file and if the file exits it will append the new data to the file
# w means write i.e if there is no file then it will create new file and if the file exits it will not append the new data instead it will rewrite the file totally
with open('simpleFile.txt','w') as f:
    f.write("This is my first file where i am writing this content in python\n")
    f.write("Need to create an AI model\n")
    f.write("you will do it ,you will create an AI model and you will get sir imppression")
print("File created succesfully")

with open('simpleFile.txt','r') as f:
    content=f.read()
    print(content)
# readlines() this will read all lines and make them as list
with open('simpleFile.txt','r') as f:
    lines=f.readlines()
    for i in lines:
        print(i.strip())#removes new lines 