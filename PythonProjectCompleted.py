#This code uses a CSV file that gives information on each Formula 1 track in use. The file has 9 headers and 76 rows of data after.

#This programme will count the total number of data records without including the headers, calculate the mean number of tracks
#per country with and without Numpy and take user input to (with erorr handling) to display all the tracks for a chosen country.

import numpy

#Opening the text file and setting f variable. Python would only accept the full file path.
f = open("C:\\Users\\awais\\source\\repos\\F1ProgrammingAssignment\\circuits.csv", 'r')
lines = f.read().split('\n') #Split the data file by line.

data_rows = str(len(lines[1:])) #Counting the array skipping the first line.
print("The number of data records in this file is " + data_rows)

countryCounts = dict() #Dictionary of counts per country
tracks = dict() #Dictionary of tracks and their country

#Get the mean number of tracks per country:
def GetMeanValues(countryCounts): 
    total = 0
    for item in countryCounts:
        total += countryCounts[item]
    meanCalc = total / len(countryCounts.keys())

#Getting the mean number of tracks per country with Numpy:
    counts = numpy.fromiter(countryCounts.values(), dtype=int)
    meanNP = numpy.mean(counts)

    print("the mean tracks per country is: " + str(meanCalc))
    print("the Numpy mean tracks per country is: " + str(meanNP))

#Increment the count for a country if it exists, otherwise set to one:
def SafeAddTrack(countryCounts, country):
    if country in countryCounts:
        countryCounts[country] += 1
    else:
        countryCounts[country] = 1

for line in lines[1:]: #every line after headings
    split = line.split(',') #splitting rows by commas to make columns
    #check the row has 9 columns
    if len(split) == 9:
        country = split[4].replace("\"", "",2) #removing quotes from text
        SafeAddTrack(countryCounts, country) #Using the SafeAddTrack function that was defined earlier
        tracks[split[2]] = country
    else:
        print("Line " + split[0] + " is not valid. ") #Error proofing to show any lines without nine data entries

GetMeanValues(countryCounts) #Using the GetMeanValues function that was defined earlier

print("The countries listed in this data file are:")
for country in countryCounts:
    print(country) #Printing a list of countries for the user to use as a guideline for their input.


#User input that allows them to display all tracks for a country, with error proofing and a way to exit.
inputName = ""
while inputName != "exit":
    inputName  = input("What country would you like to see the tracks for? Type 'exit' to quit. ")
    if inputName in countryCounts:
        for track in tracks :
            if tracks[track] == inputName:
                print(track)
    elif inputName != "exit":
        print("Not a valid track, please try again. ")