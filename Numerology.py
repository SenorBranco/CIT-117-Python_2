
#Author: Christopher Branco
#Date: April 19,2026
#Purpose: Numerology
#Reflection: Share what you liked about this assignment?
#             My favrotie part is learning about how to use class and seeing what it can do and 
#               how usefull it could be. 
#            Share what you struggled with?
#             The math part was hard lol the code that asma found helped me 
#            
#            How did you write the code to be effcient and reduce redundancy?
#            Joined your monday class
#            
#            Share two things you learned on this assignment:
#            1.writing a code using class
#            2.learning about getters 
#            

class Numerology:

    digits = {
        'a':1,'j':1,'s':1,
        'b':2,'k':2,'t':2,
        'c':3,'l':3,'u':3,
        'd':4,'m':4,'v':4,
        'e':5,'n':5,'w':5,
        'f':6,'o':6,'x':6,
        'g':7,'p':7,'y':7,
        'h':8,'q':8,'z':8,
        'i':9,'r':9,
        }
    
    def __init__(self,sName,sDOB):
        self.__name = sName
        self.__date = sDOB



        self.sDOB = self.__date.replace('/','').replace('-','')
        self.__Attitude = self.reduce  (int(self.sDOB[0:2]) + int(self.sDOB[2:4]))
        self.__Birthday = self.reduce  (int(self.sDOB[2:4]))
        self.__LifePath = self.reduce  (sum(int(sCharacters) for sCharacters in self.sDOB))
        self.__PowerName = self.reduce (self.__LifePath + sum(self.digits[sCharacters] for sCharacters in self.__name.lower() if sCharacters in self.digits))
        self.__getPersonality = self.reduce (sum(self.digits[sCharacters] for sCharacters in self.__name.lower() if sCharacters in self.digits and sCharacters not in "aeiou"))
        self.__getSoul = self.reduce (sum(self.digits[sCharacters] for sCharacters in self.__name.lower() if sCharacters in self.digits and sCharacters in "aeiou"))


    def reduce(self,iNumber):
        while (len(str(iNumber)) > 1):                             
            iNumber = (iNumber // 10) +(iNumber % 10)                                                                                     
        return iNumber   
    
    def getName(self):
        return self.__name.lower()
    
    def getBirthday(self):
        return self.__date 
    
    def getAttitude(self):
        return self.__Attitude
    
    def getBirthDate(self):
        return self.__Birthday
    
    def getLifePath(self):
        return self.__LifePath
    
    def getPersonality(self):
        return self.__getPersonality
    
    def getPowerName(self):
        return self.__PowerName

    def getSoul(self):
        return self.__getSoul
    

