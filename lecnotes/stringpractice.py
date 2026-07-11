def uppercase(s):
    s = "helloworld"
    newstring=""
    for i in range(len(s)):
        if i % 2 == 0:
            newstring+= s[i].upper()
        else:
            newstring+= s[i]
    return newstring


def combinationpairs(s):
    a = len(s)
    finalresult = a * (a-1) //2 
    return finalresult


def combintationPairs(s):
    count = 0
    for i in range(len(s)):
        for j in range(i+1, len(s)):
            if s[i] == s[j]:
                count+=1
    return count

def combinationPairs(n):
    count = 0
    for i in range(len(n)):
        for j in range(i+1, len(n)):
            if int(n[i])<int(n[j]):
                count += 1
    return count
    
def divisilabity(start, stop, val):
    count = 0
    for i in range(start,stop+1):
        if i % val == 0:
            count += 1 
    return count

def divide(n):
    newstring = ""
    for i in range(1,n+1):
        if i % 3 == 0 and i % 5 == 0:
            newstring += "buzz"
        elif i % 3 == 0:
            newstring += "bizz"
        elif i % 5 ==0:
            newstring += "bazz"
        else:
            newstring += str(i)
    print(newstring)


def pattern(n):
    for i in range(1,n+1):
        newline = ""
        for j in range(1,n+1):
            if i % 2 == 1:
                if j % 2 == 1:
                    newline += "#"
                else:
                    newline += "."
            else:
                    if j % 2 == 1:
                        newline += "."
                    else:
                        newline += "#"
        print(newline)
        
def weirdhshape(n):
    for i in range(1,n):
        newline = ""
        for space in range():


def longestrun(s):
    maxrun = 1
    currentrun = 1
    for i in range(len(s)):
        for j in range (i + 1 , len(s)):
            if s[i] == s[j]:
                currentrun += 1
                if currentrun > maxrun:
                     maxrun = currentrun
            else:
                currentrun = 1
    return maxrun
        

def remove(s,c):
    newstring = ""
    for i in range(len(s)):
        if s[i] != c:
            newstring += s[i]
        else:
            newstring += ""
    return newstring

def evenindexes(s):
    newstring = ""
    for i in range(len(s)):
        if i % 2 == 0:
            newstring += s[i]
    return newstring

def compress(s):
    newstring = ""
    for i in range(len(s)):
        currentrun = 1
        for j in range(i+1,len(s)):
            if s[i] == s[j]:
                currentrun += 1
    newstring = s[i] + currentrun

def maxl(s,maxlen):
    a = len(s)
    if len(s) > maxlen:
        newstring = s[:maxlen]
    else:
        newstring = s
    return newstring

        
