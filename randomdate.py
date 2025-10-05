import random
import time
def getrandomdate(startdate,endate):
    print("Printing random date between: ",startdate,"end: ",endate)
    randomgenerator = random.random()
    dateformat = "%m/%d/%Y"
    starttime = time.mktime(time.strptime(startdate,dateformat))
    endtime = time.mktime(time.strptime(endate,dateformat))
    randomtime = starttime + randomgenerator*(endtime - starttime)
    randomdate = time.strftime(dateformat,time.localtime(randomtime))
    return randomdate
print("Random date: ",getrandomdate("3/28/2014","12/13/2011"))