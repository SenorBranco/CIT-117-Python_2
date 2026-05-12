#Author: Christopher Branco
#Date:February 28,2026
#Purpose: Inter_Planetary_Weights_Using_Dict&Pickling
#Reflection: Share what you liked about this assignment?
#            I liked that i can revisit a old code i wrote when i was in python 1 and was good at it 
#            Share what you struggled with?
#            I struggled with uderstanding how to use pickle correctly i did not uderstand how to save the files and pull the history. 
#            
#            How did you write the code to be effcient and reduce redundancy?
#            I tried my best to write the code using the skills and methods I feel most comfortable with.
#            
#            Share two things you learned on this assignment:
#            I learned that I need more practice with pickling and using different methods in Python.

import pickle

FILENAME = 'CABplanetaryWeights.db'

def main():

    again = 'y'
        
    DictPlanetHistory = {
            "Mercury:": 0.38,
            "Venus:": 0.91,
            "Moon:": 0.165,
            "Mars:": 0.38,
            "Jupiter:": 2.34,
            "Saturn:": 0.93,
            "Uranus:": 0.92,
            "Neptune:": 1.12,
            "Pluto:": 0.066
        }
    while again.lower() == 'y':
        sNameCAB = input("What is your name? ")
        fEarth_weightCAB = float(input(f"\nNice to meet you {sNameCAB},\nWhat is your weight on Earth? "))

        fperson_weightCAB = {}

        for planetCAB,gravityCAB in DictPlanetHistory.items():
            weightCAB = fEarth_weightCAB * gravityCAB
            fperson_weightCAB [planetCAB] = weightCAB
            
        

        print (f"\nHey just to let you know {sNameCAB},\nYour Earth gravity locks you in at {fEarth_weightCAB:.2f} pounds.\nListed below are your weights on are other planets. ")
        for planetCAB, weightCAB in fperson_weightCAB.items():
            print(f"{planetCAB:10}| ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ |{weightCAB:10.2f}")
        
        again = input("Enter more data? (y/n): ")

    with open(FILENAME, "wb") as file:
        pickle.dump (FILENAME,file)
    
    with open(FILENAME, "rb") as file:
        loaded_data = pickle.load(file)


    print("The data was wrtten to", loaded_data )

main()

print("\nWarning: Weights may very in alternate universes.\nConsult your local space time authority.")