def dividebytwo(lst):
    count = 0
    for item in lst:
        if item % 2 == 0:
            count += 1
    return count

def absolutedifference(lst):
    largest = abs(lst[0] - lst[1])
    for i in range(len(lst)-1):
        diff =abs(lst[i] - lst[i+1])
        if diff > largest:
            largest = diff
    return largest

def removeduplicate(lst):
    result = []

    for item in lst:
        if result == [] or item != result[-1]:
            result.append(item)
    return result

def firstrepeat(lst):
    result = []
    for item in lst:
        if item in result:
            return item
        result.append(item)
    return None


def two_smallest_values(lst):
    if lst[0] < lst[1]:
        smallest = lst[0]
        second_smallest = lst[1]
    else:
        smallest = lst[1]
        second_smallest = lst[0]

    for i in range(2, len(lst)):
        if lst[i] < smallest:
            second_smallest = smallest
            smallest = lst[i]
        elif lst[i] < second_smallest:
            second_smallest = lst[i]

    return (smallest, second_smallest)  
            

def countkey(s):
    h = {}
    for item in s:
        count = 0
        for a in s:
            if item == a:
                count += 1
                h[item]=count
    return h

def newdic(lst):
    d = {}
    for word in lst:
        d[word] = len(word)
    return d

def sum(dic):
    sum =0
    for key in dic:
        sum += dic[key]
    return sum
    
def largest(dic):
    
    for key in dic:
        largestkey = key 
        break

    for key in dic:
        if dic[key] > dic[largestkey]:
            largestkey=key
    return largestkey

def counting(lst):
    dic = {}
    for item in lst:
        count = 0 
        for word in lst:
            if item == word:
                count +=1
                dic[item]=count
    return dic

def aaa(lst):
    dic = {}
    for word in lst:
        first = word[0]
        if first in dic:
            dic[first].append(word)
        else:
            dic[first] = [word]
    return dic



    

    


