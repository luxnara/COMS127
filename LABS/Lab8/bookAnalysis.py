#Yaren Congara                                                                    3-30-2026
#Lab8
#This code inspects a book you enter and makes a lists of the words used in that book and shows how many times they appeared




def removeNonASCII2(filename):
    import removeNonASCII
    with open (filename,"r") as file:
        data = file.read()
    result = removeNonASCII.removeNonASCII(data)
    newName = filename.replace(".txt", "") + "_clean.txt"
    with open (newName, "w") as out:
        out.write(result)
    return newName

def analyzeBook(cleanfile):
    count = {}
    with  open(cleanfile, 'r') as f:
        for line in f:
            for word in line.split(): 
                word = word.replace('_', '').replace(',','').replace('.','').replace('"','')
                word = word.replace('-', '').replace('?', '').replace('!', '').replace("'", "")
                word = word.replace('(', '').replace(')', '').replace(':', '').replace('[', '')
                word = word.replace(']', '').replace(';', '').lower()
                if word.isalpha():
                    if word in count:
                        count[word] = count[word] +1
                    else:
                        count[word] = 1
    return count
    
    
def outputAnalysis(count, cleanfile):
    keys = list(count.keys())
    keys.sort()

    newName = cleanfile.replace(".txt" , "") + "_analysis.txt"

    with open (newName,'w') as out:
        for word in keys:
            out.write(word + " " + str(count[word]))
            out.write('\n')

def main():
    filename = input("Enter the name of your .txt file: ")
    cleanfile = removeNonASCII2(filename)
    count = analyzeBook(cleanfile)
    outputAnalysis(count,cleanfile)




if __name__ == "__main__":
    main()