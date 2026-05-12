#Author: Christopher Branco
#Date:February 3,2026
#Purpose: Password Validator
#Reflection: Share what you liked about this assignment?
#             I liked that this assignment helped me get better as a coder and learn new methods. 
#             It gave me more practice working with strings, loops, and condition checks. 
#             It improved my understanding of how to validate user input.
#
#            Share what you struggled with?
#             I struggled with the dictionary part. I was confused about what a dictionary is and where I should use it in my code
#            
#            How did you write the code to be effcient and reduce redundancy?
#             I had to reach out to prof C and he gave me ALOT of help 
#            
#            Share two things you learned on this assignment:
#            1.Dict
#            2.Conditions 



def Valid_Password (sPasswordCAB,sInitialsCAB):

    bValid = True
    bHas_Uppercase = False
    bHas_Lowercase = False
    bHas_Digit = False
    bHas_Special = False


    if len(sPasswordCAB) < 8 or len(sPasswordCAB)  > 12:
        print("Error: Password length must be between 8 and 12 ")
        bValid = False


    if sPasswordCAB.lower().startswith("pass"):
        print("Error: Password can NOT start with Pass! ")
        bValid = False

    if sPasswordCAB.lower().find(sInitialsCAB.lower()) >= 0:
        print(f"Error: Password can NOT have your Initials {sInitialsCAB} ")
        bValid = False
    
    charCount = {}
    while True:

        for ch in sPasswordCAB:
            if ch in charCount:
                charCount[ch] += 1
            else:
                charCount[ch] = 1

        for key,value in charCount.items():
            if value > 1:
                print('Character: ',key,'is in the code: ',value,'Times')
                bValid = False
        break
    
    for ch in sPasswordCAB:
        if ch.isupper():
            bHas_Uppercase = True
        elif ch.islower():
            bHas_Lowercase = True
        elif ch.isdigit():
            bHas_Digit = True
        elif ch in ['!','@','$','#','%','&']:
            bHas_Special = True

    if bHas_Uppercase == False:
        print("Error: Password must contain at least one upper. ")
        bValid = False
    
    if bHas_Lowercase == False:
        print("Error: Password must contain at least one lower. ")
        bValid = False
    
    if bHas_Digit == False:
        print("Error: Password must contain at least one number between 0 and 9. ")
        bValid = False
    
    if bHas_Special == False:
        print("Error: Password must contain at least one of these special characters: !, @, #, $, %, & ")
        bValid = False
    return bValid



def main():
    sNameCAB = input("Enter full name first and last such as John Smith: ").capitalize()
    sNameParts = sNameCAB.split()
    sInitialsCAB = sNameParts[0][0] + sNameParts[1][0]
    
    while True:
        sPasswordCAB = input(f"Enter a valid password {sNameCAB}: ")

        bValidCAB = Valid_Password(sPasswordCAB, sInitialsCAB)

        if bValidCAB:
            print(f"Access granted {sNameCAB}")
            print("★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★")
            print("Welcome, secret agent.")
            break


main()



print("This code was written by a BABY 👶.")

