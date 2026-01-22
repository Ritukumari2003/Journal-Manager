
def addEnteries():
    data = input("Put the new Journal Entry: ")
    with open("Journal Enteries.txt","a",encoding="utf-8") as f:
        f.write(data + "\n")
    print("Entry added successfully!")

def readEnteries():
    try:
        with open("Journal Enteries.txt", "r",encoding="utf-8") as f:
            print("\n--- Journal Entries ---")
            print(f.read())
    except Exception as E:
        print("File Not Found!!",E)

def searchEnteries():
    value = input("Enter the search word:")
    try:
        with open("Journal Enteries.txt","r",encoding="utf-8") as f:
            lines = f.readlines()
            for line in lines:
                if value.lower() in line.lower():
                    print(line.strip())
                    return
            print("Search Word not found!!")
    except Exception as E:
        print("File Not Found!!",E)


if __name__ == '__main__':

    while True:
        print("\n=========File Journal Manager========")
        print("1. Add Entry\n2. Read All Enteries\n3. Search Enteries\n4. Exit")
        n = int(input("Enter Your Choice (1-4): "))

        if n == 1:
            addEnteries()
        elif n == 2:
            readEnteries()
        elif n == 3:
            searchEnteries()
        elif n == 4:
            print("Good Bye...")
            break
        else:
            print("Please Enter Valid Choice(1-4)!!")