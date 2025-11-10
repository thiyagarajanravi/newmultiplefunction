class Testtextfile():
    def sub_fields():
        sub_fields=["Machine Learning",
                    "Neural Networks",
                    "Vision",
                    "Robotics",
                    "Speech Processing",
                    "Natural Language Processing"
                   ]
        sub_fields1='\n'.join(sub_fields)
        print("Sub-fields in AI are:")
        print(sub_fields1, sep=", ")

    def oddEven():
        oddEven=int(input("Enter a number:"))
        if((oddEven%2)==1):
            print(oddEven,"is Odd number")
        else:
            print(oddEven,"is Even number")

    def Elegiblity():
        Gender=input("Your Gender:")
        Age=int(input("Your Age:"))
        if(Gender=="Male"):
            if(Age>=21):
                print("Eligible")
            else:
                print("Not Eligible")
        elif(Gender=="Female"):
            if(Age>=18):
                print("Eligible")
            else:
                print("Not Eligible")
        else:
            print("Invalid Input")