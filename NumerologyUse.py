import Numerology as Numerology

def main():

    while True:
        sName = input("What is your name? ")
        sDOB = input("What is your date of birth? ")

        Numbers = Numerology.Numerology(sName,sDOB)

        print("\n----------------------------")
        print("Client Name:",Numbers.getName())
        print("Client DOB:",Numbers.getBirthday())
        print("\n-----LIFE PATH NUMBERS------")
        print("Life Path:",Numbers.getLifePath())
        print("Attitude Day Number:",Numbers.getAttitude())
        print("Birth Day Number:",Numbers.getBirthDate())
        print("Personality Number:",Numbers.getPersonality())
        print("Power Name Number:",Numbers.getPowerName())
        print("Soul Number:",Numbers.getSoul())
        print(f"-----------------------------")

        KeepItGoing = input("Would you like to enter a new name? (Y/N): ").upper()
        if KeepItGoing == 'N':
            print("-------ADEUS-------")
            break
main()


