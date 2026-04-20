a=[10,20,30,40,50]
a.append(50)
a.append(5)
a.append(6)
a.append(7)
print(a)

print()

a.remove(50)
print(a)

if 99 in a:
    a.remove(99)

a.pop()
print(a)
a.pop(2)
print(a)

print()

a.sort()
print(a)
a.reverse()
print(a)

slice = a[2:4]
print(slice)

print()

b=a
print(a,b)
b[0] = 99
print(a,b)  # changes both [0]
b=a.copy()
b=a[:]      #both to fix that

print(b[-1])

empty = []
empty.append(5)

for num in a:
    if num >= 20 and num <= 100:
        empty.append(num)
print(empty)

print()

empty = [0] * 5  #5 zeros
print(empty)
empty[0] = 50
print(empty)

print()

squares = []
for i in range (1,10):
    squares.append(pow(i,2))
print(squares)

#or

squares2 = [x * x for x in range(1,10) if x%2 == 0]  #list comprehension
print(squares2)

print()


aset = set()
aset.add(1)
aset.add(1)
aset.add(2)
aset.add(3)
aset.add(3)
print(aset) #no duplicates
no_dups = set([1,1,1,2,2,2,3,3,3,4,4,4,5,5]) #trick to remove duplicates, cast to a set
print(no_dups)

print()

fav_foods = {'theo' : 'burger', 'vinvent' : 'pasta' , 'sean' : 'gummies' , 'luke' : 'burrito' , 'jerry' : 'ramen'}
print(fav_foods)

food = fav_foods['theo']
print(food)

if 'anthony' in fav_foods:
    food = fav_foods['anthony']
else:
    fav_foods['anthony'] = 'pizza'

food = fav_foods.get('owen', 'chicken') #adding default parameter chicken, will get error if owen not in dictionary
print(food)  #none is null

for key,value in fav_foods.items():
    print(key,value)
for key in fav_foods:
    print(key)

