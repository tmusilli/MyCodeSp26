# single line comment
'''
multi line comments
comment

CTRL frwd slash and highlight to comment them out
'''
# 1
# 2
# 3

x=100//10 #floor division
print(x)
y=1.5
x=int(y)
print(x)

min_value = min(1,3)
min_value2 = min([4,3,5,6])
print(min_value,min_value2)

r = 2**4
r2 = pow(2,4)
print(r, r2)

if x > 10:
    x=5
    y=100
if x>15 and y<8:  #same for or
    z = 10
if x>=12:
    d=67
elif x>69:
    d=21
else:
    y=1

for i in range(5):
    print(i)

list=[9,11,13]
for w in list:
    print(w)

print("here")

lst = [1,2,3,4,5]
for i in range(len(lst)-1,0,-1):  #start, stop before, iterate
    print(i, lst[i])

for i,val in enumerate(lst): #goes through whole list for both index and value
    print(i,val)

for value in lst:  #for each
    print(value)

count = 0
while count < 10:
    print(count)
    count+=1

print()

#loop excercise
for i in range(1,21):
    if i%3 == 0:
        print(i)



total = 0
num = 1
while num <=50:
    if num % 2 == 0:
        total += num
    num += 1
print(total)


numbers = [5,8,2,15,10,3,7]
for n in numbers:
    if n > 5:
        print(n)


number2 = [1,2,3,4,5]
running_sum = []
total = 0
for num in number2:
    total += num
    running_sum.append(total)
print(running_sum)

print()

#functions

def hello():
    print("hi")
hello()

def greeting(name="friend",): #with default parameter if called with no parameter
    print("Hey",name)
greeting("Taylor")
greeting()

def swap(lst):
    temp = lst[0]
    lst[0] = lst[-1]
    list[-1] = temp
lst = [0,3,8,4,5]
print(lst[-1]) #last in the list always
swap(lst)
print(lst)

lst = [15,12,8,34,69]
swap(lst)
print(lst)

print()

#strings

demo = "Bob's email address is"
email = "bob@gmail.com"
my_string = demo+" "+email
print(my_string)

for c in demo:
    print(c)
last_char = email[-1]
print(last_char)

if "gmail" in email:
    print("has gmail")
#slicing
domain=email[4:]
other = email[:5]
print(domain)
print(other)
