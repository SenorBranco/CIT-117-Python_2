#Author: Christopher Branco
#Date: May 02,2026
#Purpose: Numerology with inheritance
#Reflection: Share what you liked about this assignment?
#             My favrotie part was learning about inheritance
#            Share what you struggled with?
#            it took me a lot of time to get numerolgy in to the class
#            it took me some time to get it working.
#            How did you write the code to be effcient and reduce redundancy?
#            used inhertance so i dont have use code over again 
#            Share two things you learned on this assignment:
#            1.writing a code using inhertance
#            2.useing @property
#            

from Numerology import Numerology

class NumerologyLifePathDetails (Numerology):
    def __init__(self,sName,sDOB):
        super().__init__(sName, sDOB) 

    @property
    def sName(self):
        return self.getName().lower()
    
    @property
    def Birthday(self):
        return self.getBirthday()
    
    @property
    def Attitude(self):
        return self.getBirthDate()
    
    @property
    def BirthDate(self):
        return self.getBirthDate()
    
    @property
    def LifePath(self):
        return self.getLifePath()
    
    @property
    def Personality(self):
        return self.getPersonality()
    
    @property
    def PowerName(self):
        return self.getPowerName()

    @property
    def Soul(self):
        return self.getSoul()
    
    @property 
    def LifePathDescription(self):
    
        PathOfLife = self.LifePath
    
        Description = {
                1: "The Independent: Wants to work/think for themselves.",
                2: "The Mediator: Avoids conflict and wants love harmony.",
                3: "The Performer: Likes music, art and to perform or get attention ",
                4: "The Teacher Truth Seeker: Is meant to be a teacher or mentor and is truthful.",
                5: "The Adenturer: Likes to travel and meet, often a extrovert.",
                6: "The Inner Child: Is meant to be parent and/or one that is young at heart.",
                7: "The Naturalist: Enjoy nature and water and alternative life paths, open to spirituality.",
                8: "The Executive: Gravtitates to money and power.",
                9: "The Humanitarian: Helps others and/or experiences pain and learns the hard way"
                }
        return Description.get(PathOfLife,f"Not in the sytem : {PathOfLife}")