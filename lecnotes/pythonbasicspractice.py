def count_positive(nums):
    count = 0
    for item in nums:
        if item > 0:
            count+=1
    return count

def total_nums(nums):
    total = 0 
    for item in nums:
        total+=item
    return total

def get_evens(nums):
    newList = []
    for item in nums:
        if item % 2 == 0 :
            newList.append(item)
    return newList

def find_biggest(nums):
    biggest = nums[0]
    for item in nums:
        if item > biggest:
            biggest = item
    return biggest

def is_valid_score(score):
    if score >= 0 and score <= 100:
        result = True
    else:
        result = False
    return result

def count_a(word):
    count = 0
    for item in word:
        if item == "a":
            count+=1
    return count

def remove_a(word):
    without_a = ""
    for item in word:
        if item != "a":
            without_a += item
    return without_a

def greater_than_3(words):
    count = 0
    for item in words:
        if len(item)>3 :
            count+=1
    return count


def double_nums(nums):
    double = []
    for item in nums:
        item = item * 2
        double.append(item)
    return double

def starts_with_a(words):
    starts_with_a = []
    for item in words:
        if item[0] == "a":
            starts_with_a.append(item)
    return starts_with_a

def sum_positive(nums):
    sum = 0
    for item in nums:
        if item > 0:
            sum += item
    return sum
    

def count_greater_than_first(nums):
    count = 0
    for item in nums:
        if item > nums[0]:
            count +=1
    return count

def find_smallest(nums):
    smallest = nums[0]
    for item in nums:
        if item < smallest:
            smallest = item
    return smallest

def count_positive_even(nums):
    count = 0 
    for item in nums:
        if item > 0:
            if item % 2 == 0:
                count+=1
    return count

def count_short_or_a(words):
    count = 0
    for item in words:
        if len(item) < 4 or item[0] == "a":
            count+=1
    return count


def outside_range(nums):
    new_list = []
    for item in nums:
        if item < 0 or item >10:
            new_list.append(item)
    return new_list






count = o 
for i in range (1,21):
    if i % 3 == 0:
        count+=1
print(count)

for i in range (1,6):
    print (i**2)

for i in range (1,15):
    if i % 2 != 0:
        print(i)


for i in range (10,0,-1):
    print(i)





for item in word:
    print(item)

count = 0
for item in word:
    if item == ("a","e","i","o","u"):
        count +=1
return count

count = 0
for item in word:
    if item == "a":
        count+=1
return count

largest = 1
current =1 
for i in range (0,len(word)):
    if word[i] == word[i+1]:
        current+=1
        if current > largest:
            largest = current 
    else:
        current = 1


word = ""
for i in range (len(firstword)-1, -1, -1):
    word += firstword[i]
return word

for i in range (len(s)):
    if i % 2 == 0:
        print(word[i])
        
newstring = ""
for item in word:
    if item == "a":
        newstring += "x"
    else:
        newstring+= item

count = 0
for item in word:
    if item == item.upper():
        count+=1
return count



word = ""
for i in range (len(firstword)-1, -1, -1):
    word += firstword[i]

if word == firstword:

count = 0
for item in strin:
    if item == " ":
        count+=1

total = 0
for item in lst:
    total+=item

largest = lst [0]
for item in lst:
    if item > largest:
        largest = item
count = 0
for item in lst:
    if item == x:
        count += 1

nlst = []
for item in lst:
    if item not in nlst:
        nlst.append(item)


longest = 1
current = 1

for i in range (len(lst),0):
    if lst [i] > lst[i-1]:
        current +=1
        if current > longest:
            longest = current 
    else: 
        current = 1