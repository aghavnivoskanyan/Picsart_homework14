#1
numbers = [14, 25, 8, 42, 17, 36]
print(numbers[0]+numbers[len(numbers)-2]+numbers[len(numbers)-1])

#2
fruits = ["apple", "banana", "orange", "kiwi"]
fruits.append('mango')
fruits.remove('banana')
fruits[2]='pear'
print(fruits)

#3
numbers = [10, 20, 30, 40, 50, 60, 70, 80]
nums1=numbers[1:4]
print(nums1)
nums2=numbers[::2]
print(nums2)
nums3=numbers[-1::-2]
print(nums3)
nums4=numbers[4::]
print(nums4)

#4
employee = ("David", 28, "Developer", 450000)
name, age, position, salary=employee
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Position: {position}")
print(f"Salary: {salary}")

#5
num=int(input('mutqagreq amboxj tiv'))
if num//100==0:
    print('Two-digit number')

#6
num1=int(input('mutqagreq amboxj tiv'))
num2=int(input('mutqagreq amboxj tiv'))
num3=int(input('mutqagreq amboxj tiv'))
list=[num1, num2, num3]
max=num1
for num in list:
    if num>max:
        max=num
print(max)

#7
book = {"title": "Python Basics",    "author": "John Smith",    "price": 5000}
book.update({"price": 6500})
book.update({"pages": 250})
(book.pop("author"))
print(book)

#8
a = {1, 3, 5, 7, 9}
b = {2, 3, 5, 8, 9}
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
print(a.symmetric_difference(b))

#9
N=int(input('mutqagreq drakan amboxj tiv'))
for num in range(1,N+1):
    if num%4==0 and num%6!=0:
        print(num)

#10
numbers = [12, -5, 0, 18, -7, 23, 0, -2, 9]
positive=0
negative=0
zero=0
for num in numbers:
    if num>0:
        positive+=1
    elif num<0:
        negative+=1
    else:
        zero+=1
res={"Positive": positive, "Negative": negative, "Zero":zero}
print(res)

#11
numbers = [15, 8, 23, 4, 42, 11, 6]
min=numbers[0]
max=numbers[0]
for num in numbers:
    if num>max:
        max=num
    elif num<min:
        min=num
print(max-min)

#12
string=input('mutqagreq toxy')
upper=0
lower=0
digits=0
spaces=0
for i in string:
    if i.islower():
        lower+=1
    elif i.isupper():
        upper+=1
    elif i.isspace():
        spaces+=1
    elif i.isdigit():
        digits+=1
res={"Uppercase": upper, "Lowercase":lower, "Digits": digits, "Spaces": spaces}
print(res)

#13
numbers = [3, 8, 12, 5, 7, 20, 16, 9]
Even=[]
Odd=[]
for num in numbers:
    if num%2==0:
        Even.append(num)
    else:
        Odd.append(num)
print(Even, Odd)

#14
x=int(input('mutqagreq voch bacasakan amboxj tiv'))
maximum=0
while x!=0:
    digit=x%10
    if digit>maximum:
        maximum=digit
    x//=10
print(maximum)

#15
products = {    "Laptop": 350000,    "Mouse": 8000,    "Keyboard": 15000,    "Monitor": 120000,    "Headphones": 25000}
new_dict={}
for key, value in products.items():
    if value<=30000:
        new_dict[key]=value
print(new_dict)

#16
numbers = [4, 7, 4, 2, 7, 9, 2, 5, 4]
unique=[]
for num in numbers:
    if num not in unique:
        unique.append(num)
print(unique)

#17
word1=input('mutqagreq bary')
word2=input('mutqagreq bary')
word1=set(word1)
word2=set(word2)
if word1==word2:
    print('Same characters')

#18
count=0
total=0
while True:
    x=int(input('mutqagreq amboxj tver'))
    if x==0:
        break
    count+=1
    total+=x
if count!=0:
    print(count)
    print(total)
    print(total/count)
else:
    print('No numbers entered')

#19
x=int(input('mutqagreq drakan amboxj tiv'))
for i in range(2,x//2+1):
    if x%i==0:
        print('Not a prime number')
        break
else:
    print('Prime number')

#20
text = "python is easy and python is powerful"
words=text.split()
dc={}
for word in words:
    dc[word]=words.count(word)
print(dc)

#21
numbers = [4, 7, 2, 4, 9, 7, 5, 8, 2]
numbers=sorted(numbers)
unique=set()
repeated=set()
for i in range(len(numbers)-1):
    if numbers[i]==numbers[i+1]:
        repeated.add(numbers[i])
        i+=1
unique=set(numbers)-repeated
print(unique)
print(repeated)