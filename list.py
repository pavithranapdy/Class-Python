# list is used to store multiple values in a single variable

# allow duplicates
# indexed
# changable
# ordered

myList = [10,20,30,40,10,40]
print(myList)
print(type(myList))

print(myList[0])

myList[2] = 60

print(myList)

# list constructor
list2 = list(("aaa","bbb","ccc"))
print(list2)

#
list3 = ["aaa","ST01",987584396743,True,10,78.4]
print(list3)


# append(): Adds an element at the end of the list.
# extend(): Adds multiple elements to the end of the list.
# insert(): Adds an element at a specific position.
# clear(): removes all items.

myList.append(100)
print(myList,"append")

myList.insert(1,450)
print(myList,"insert")

# myList.extend(list3)
# print(myList,"extend")

# remove(): Removes the first occurrence of an element.
# pop(): Removes the element at a specific index or the last element if no index is specified.
# del statement: Deletes an element at a specified index.

# myList.remove(40)
# print(myList,"remove")

# myList.pop(0)
# print(myList,"pop")
# myList.pop()
# print(myList,"pop")

# del myList[0] 
# print(myList,"del")

for i in myList:
    print(i)

myList.sort()
print(myList,"sortedList")
myList.reverse()
print(myList,"reverse")