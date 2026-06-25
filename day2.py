nums = [1,2,3,4,5]

nums.append(6)
print(nums)

#.append adds an element to the end of the list. In this case, we are adding the number 6 to the list `nums`. After appending, the list will be [1, 2, 3, 4, 5, 6].
#[] notates a list in Python. Lists are ordered collections of items that can be of any data type. In this case, `nums` is a list of integers.

#nums.remove(3)
print(nums)


#.remove removes the first occurrence of a specified value from the list. In this case, we are removing the number 3 from the list `nums`. After removing, the list will be [1, 2, 4, 5, 6].

print(len(nums))
#len() returns the number of items in a list. In this case, it will return 5, since there are 5 elements in the list `nums` after removing the number 3.

#names = ["Sam"]

#name = input("What is your name? ")
#names.append(name)
#print(names)


for shit in nums:
    print(shit)