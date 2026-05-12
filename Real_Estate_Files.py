#Author: Christopher Branco
#Date: April 3 2026
#Purpose: List and Real Estate Analyzer Using Files 
#Reflection: Share what you liked about this assignment?
#             I liked learing how to save a csv file and then using it my code 
#
#            Share what you struggled with?
#             I had a hard time with this project i used the sample code sales_report1 to help
#               me with it (I was wondering if the is any tutoring ) 
#            
#            How did you write the code to be effcient and reduce redundancy?
#             Learning this week that i need to follow instructions in the right order.
#            
#            Share two things you learned on this assignment:
#            1.Opening a csv file 
#            2.I learned how to separate list for each column in the file

import csv

def getMedianCAB(listValuesCAB):
    listValuesCAB.sort()
    iLengthCAB = len(listValuesCAB)
    if iLengthCAB % 2 == 1:
        return listValuesCAB[iLengthCAB // 2]
    else:
        fMid1CAB = listValuesCAB[iLengthCAB // 2]
        fMid2CAB = listValuesCAB[iLengthCAB // 2 - 1]
        return (fMid1CAB + fMid2CAB) / 2

def getDataInputCAB():
    listDataCAB = []
    sFileNameCAB = 'RealEstateData.csv'

    with open(sFileNameCAB, 'r') as fileCAB:
        csv_readerCAB = csv.reader(fileCAB)
        next(csv_readerCAB)  
        for rowCAB in csv_readerCAB:
            listDataCAB.append(rowCAB)
    return listDataCAB

def main():
    listAllRecordsCAB = getDataInputCAB()
    
    listPricesCAB = []
    dictCityCAB = {}
    dictZipCAB = {}
    dictTypeCAB = {}

    for listPartsCAB in listAllRecordsCAB: 
        sCityCAB = listPartsCAB[1]
        sZipCAB = listPartsCAB[2]
        sTypeCAB = listPartsCAB[7]
        fPriceCAB = float(listPartsCAB[8])

        listPricesCAB.append(fPriceCAB)

        if sCityCAB in dictCityCAB:
            dictCityCAB[sCityCAB] += fPriceCAB
        else:
            dictCityCAB[sCityCAB] = fPriceCAB

        if sZipCAB in dictZipCAB:
            dictZipCAB[sZipCAB] += fPriceCAB
        else:
            dictZipCAB[sZipCAB] = fPriceCAB

        if sTypeCAB in dictTypeCAB:
            dictTypeCAB[sTypeCAB] += fPriceCAB
        else:
            dictTypeCAB[sTypeCAB] = fPriceCAB

    fMinCAB = min(listPricesCAB)
    fMaxCAB = max(listPricesCAB)
    fTotalCAB = sum(listPricesCAB)
    fAvgCAB = fTotalCAB / len(listPricesCAB)
    fMedianCAB = getMedianCAB(listPricesCAB)

    print("\n--------------------------------")
    print(f"Minimum:       $ {fMinCAB:15,.2f}")
    print(f"Maximum:       $ {fMaxCAB:15,.2f}")
    print(f"Total:         $ {fTotalCAB:15,.2f}")
    print(f"Average:       $ {fAvgCAB:15,.2f}")
    print(f"Median:        $ {fMedianCAB:15,.2f}")
    print("--------------------------------")
    
    print("\n------ Summary by City ----------")
    for sKeyCAB, fValCAB in dictCityCAB.items():
        print(f"{sKeyCAB:15}: ${fValCAB:15,.2f}")
    print("---------------------------------")
    
    print("\n------ Summary by Zip -----------")
    for sKeyCAB, fValCAB in dictZipCAB.items():
        print(f"{sKeyCAB:15}: ${fValCAB:15,.2f}")
    print("---------------------------------")
    
    print("\n---- Summary by Property Type ---")
    for sKeyCAB, fValCAB in dictTypeCAB.items():
        print(f"{sKeyCAB:15}: ${fValCAB:15,.2f}")
    print("---------------------------------")

main()





