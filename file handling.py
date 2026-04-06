#file handling
'''
a=open("pooja.txt","w")
a.write("codegnan")
a.close()
'''
'''
a=open("pooja.txt","w")
a.write("python")
a.close()'''

'''with open("file.txt", "w") as f:
    f.write("Line 1\n")
    f.write("Line 2\n") ''' # by using with we can avoid the leaks and automtically close the file

'''with open("file.txt", "w") as f:
    f.write(str(100))
    f.write("araivnf\n")'''

'''name = "Aravind"
age = 21

with open("student.txt", "w") as f:
    f.write("Name: " + name + "\n")
    f.write("Age: " + str(age))'''
#append  (adds the content)
'''with open("file.txt", "a") as f:
    f.write("New Line\n")'''
'''
a=open("pooja.txt","a")
a.write("codegnana it solutions")
a.close()
'''

'''
a=open("pooja.txt","w")
b=input("enter the data:")
a.write(b)
a.close()
'''
'''
a=open("pooja.txt","w")
a.write(input("enter the data:"))
a.close
'''

#read

a=open("pooja.txt")
#print(a.read())#it will displays the entire content
#print(a.readline()) #it will displays the first line
#print(a.readlines()) # it wil displays the with\n
#print(a.read(2))#it will displays rhe no.of characters



#writelines -> it makes the obj side by side and write the list of strings
'''names=["aravind\n","revanth\n","ajay\n"]
a=open("pooja.txt","w")
a.writelines(names)
a.close()'''
'''
names=["aravind","revanth","ajay"]
a=open("pooja.txt","w")
a.writelines("\n".join(names))
a.close()
'''

'''
a=open("data.py")
print(a.read())'''
'''
a=open("search-ms:displayname=Search%20Results%20in%20Desktop&crumb=System.Generic.String%3Adata&crumb=location:C%3A%5CUsers%5Caravi%5COneDrive%5CDesktopdata.py")
print(a.read())'''
