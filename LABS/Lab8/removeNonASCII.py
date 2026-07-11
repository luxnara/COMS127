#Yaren Congara                                                                3-30-2026
#Lab 8
#This file removes the non ASCII characters from the file we give

def main():
    fName = str(input("Can you enter the name fo your file? :"))
    clean = removeNonASCII(fName)
    newFile(clean,fName)


def fileEdit(fName):
    file = open(fName,"r")
    data = file.read()
    return(data)

def removeNonASCII(fName):
    clean = ""
    a = fileEdit(fName)
    for item in a:
        if ord(item) <= 127:
            clean += item
    return clean

def newFile(clean,fName):
    newName = fName.replace(".txt" , "") + "_clean.txt"
    result = open (newName,'w')
    result.write(clean)
    
if __name__ == "__main__":
    main()