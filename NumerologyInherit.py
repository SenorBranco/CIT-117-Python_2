
import NumerologyLifePathDetails as Digits

def main():

    while True:
        sName = input("\nWhat is your Name? ")
        sDOB = input("What is your date of birth? ")

        Numbers = Digits.NumerologyLifePathDetails(sName,sDOB)

        print("\n----------------------------")
        print(f"Client Name:{Numbers.sName}")
        print(f"Client DOB:{Numbers.Birthday}")
        print("\n-----LIFE PATH NUMBERS------")
        print(f"Life Path: {Numbers.LifePath}")
        print(f"Attitude Day Number:{Numbers.Attitude}")
        print(f"Birth Day Number:{Numbers.BirthDate}")
        print(f"Personality Number:{Numbers.Personality}")
        print(f"Power Name Number:{Numbers.PowerName}")
        print(f"Soul Number: {Numbers.Soul}")
        print(f"Life Path Description:\n{Numbers.LifePathDescription}")
        print("---------------------------")

        KeepItGoing = input("Would you like to enter a new name? (Y/N): ").upper()
        if KeepItGoing == "N":
            print("---------ADEUS---------")
            break
main()

