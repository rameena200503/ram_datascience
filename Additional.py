print ("Welcome to python !!!")

num1 = 700
num2 = 500
add = num1 + num2
print("Additional :", add);

num3 = -1000

print("Negative:", num3)

price = 100.00
pi = 89.976

print("price:",price)
print("pi:",pi)

is_login = True
is_logout = False
print("is_login:",is_login)
print("is_logout:",is_logout)

name = "RamPrakash"
print(name[0])
print(len(name))
print(name.upper())
print(name)

x= name.lower()
y= name.upper()

print("Name:",x)
print ("Name:",y)

list= [10,20,30,40]
print("list",list)

list.append(50)
list.append(70)
list.append(60)
list.remove(30)


list[0] = 100
print("list",list)

list = [1000,2000,3000,4000,5000,6000]

for num in list:
    print(num)
    print(type(list))

language = {


    "frontEnd": "ReactJS",
    "backend": "Python",
    "Database": "Sql Server",
    "CLoud": "Azure",
    "AI": "Gen AI",
    "frontEnd1": "Nod JS",

}
print("language :", language)
print(language["Database"])
print(language["CLoud"])
            
language["upcoming"] = "Agents AI"
print("language :", language)

calculate = { 
          
          "+" : lambda num4,num5 : num4+num5
}
print(calculate["+"](7000,9000))