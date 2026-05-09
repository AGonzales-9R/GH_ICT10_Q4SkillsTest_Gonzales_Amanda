# NumPy and MATT Plotting Library
from pyscript import *
import numpy as np
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)
import sys
import matplotlib.pyplot as plt

class Graph:
        def __init__(self, graphTitle, labelX, labelY, day, numAbsences): 
            self.graphTitle = graphTitle # att
            self.labelX = labelX # att
            self.labelY = labelY # att
            self.numAbsences = numAbsences # att
            self.day = day # att
        
        def generateAbsenceGraph(self): # displays the graph in the output div
            plt.figure()
            fig, ax = plt.subplots(figsize=(7,4))
            ax.plot(self.day, self.numAbsences, marker = 'o') 
            ax.set_title(self.graphTitle)
            ax.set_xlabel(self.labelX)
            ax.set_ylabel(self.labelY)
            ax.grid()
            display(fig, target = 'output', append = 'False')


def sortEnterdDay(orderOfDay): # sorts the days inputted by the user from Monday to Friday
    if orderOfDay == 0: 
        sortedEnterdDay[orderOfDay] = "Monday"
    elif orderOfDay == 1:
        sortedEnterdDay[orderOfDay] = "Tuesday"
    elif orderOfDay == 2:
        sortedEnterdDay[orderOfDay] = "Wednesday"
    elif orderOfDay == 3:
        sortedEnterdDay[orderOfDay] = "Thursday"
    elif orderOfDay == 4:
        sortedEnterdDay[orderOfDay] = "Friday"

#globals
daysOfTheWeek = {'Monday': 0, 'Tuesday': 1, 'Wednesday': 2, 'Thursday' : 3, 'Friday' : 4}
graphTitle = "Grade 10 Ruby Weekly Attendance (Absences) of S.Y. 25-26"
xlabel = "Day"
ylabel = "Number of Absences"
enterdDay = np.array([])
sortedEnterdDay = np.array(["|1stDay", "|2ndDay", "|3ThirdDay", "|ForthDay", "|5thDay"])
sortedEnterdNumOfAbsences = np.array([0, 1, 2, 3, 4])
orderOfDay = int
displayDay = ""
detectMissingDay = np.array([])

def saveAbsenceDetails(event = None): # accepting and recording the # of absences per day inputted by the user
    
    if event:
        event.preventDefault() # called when the "Submit" button is clicked
        
        global sortedEnterdDay 
        global enterdDay
        global sortedEnterdNumOfAbsences

        if np.size(enterdDay) == 0: # to check if this is the first input of the user per week (# of absences for that day)
            # sorts the day 
            enterdDay = np.array([document.getElementById("inputDay").value])
            orderOfDay = daysOfTheWeek.get(document.getElementById("inputDay").value)
            sortEnterdDay(orderOfDay)
            # records the # absences inputted by the user for the day and matches it with the corresponding day inputted by the user
            sortedEnterdNumOfAbsences[orderOfDay] = int(document.getElementById("inputAbsences").value)
            display(f"Absence details for {document.getElementById("inputDay").value} have been saved.", target = 'output', append = False)
        
        elif document.getElementById("inputDay").value in enterdDay: # checks if you have entered a value for that day already
                display(f"Absence details for {document.getElementById("inputDay").value} have already been entered. Please enter absence details for a different day or refresh the page if you want to correct an entry.", target = 'output', append = False)
            
        else: # saves the value the user inputted for the suceeding days (not first day)
            # sorts the day
            enterdDay = np.append(enterdDay, [document.getElementById("inputDay").value])
            orderOfDay = daysOfTheWeek.get(document.getElementById("inputDay").value)
            sortEnterdDay(orderOfDay)
            # records the # absences inputted by the user for the day and matches it with the corresponding day inputted by the user
            sortedEnterdNumOfAbsences[orderOfDay] = int(document.getElementById("inputAbsences").value)
            display(f"Absence details for {document.getElementById("inputDay").value} have been saved.", target = 'output', append = False)


def createGraph(event = None): # generating the graph
    if event:
        event.preventDefault()
        global detectMissingDay

        display("", target = 'output', append = False)

        detectMissingDay = np.char.find(sortedEnterdDay, "|")
        
        if 0 in detectMissingDay: # checks if the user inputted # of absences for all days of the week (Monday to Friday)
            display(f"You have only entered number of absences for:", target = 'output')
            for y in sortedEnterdDay: # shows the days that you have not entered the # of absences for
                if "|" not in y:
                    display(f"{y}", target = 'output')
            display(f"Please enter number of absences for the other days before you generate graph.", target = 'output')

        else: # calls the generate graph function
            newGraphDetails = Graph(graphTitle, xlabel, ylabel, sortedEnterdDay, sortedEnterdNumOfAbsences)
            newGraphDetails.generateAbsenceGraph()