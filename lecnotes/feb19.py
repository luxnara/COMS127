# the answer is 'short circuit evaluation.
#Basically, 




#Basically;
# ' and' stops when it sees something Falsy
# 'or' stops when it sees something Truthy 
# 'not' just flips the truthiness and returns True or False 

#break and continue (useful for loops)






def main():
    # 'and' test
    # print ((0 and (5/0))

    # 'or' test
    print (0 or not (5/ (not 0)))

    #break test 
    
    for j in range(1,4):
        for i in range (1,11):
            if i==5:
                break
            print(j, i)
    print("Loop finished!")

if __name__ == "__main__":
    main()