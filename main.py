import random

import time


def getRandomdate(stardate,endDate):
    print("printing random date between", stardate,"and",endDate)
    Random_generator = random.random
    dateformat = '%d/%m/%y'
    starttdate = time.mktime(time.strptime(stardate,dateformat))
    endtime = time.mktime(time.strptime)(endDate, dateformat)
    randomTime = starttdate - Random_generator *(endtime - starttdate)
    randomdate = time.strftime(dateformat,  time.localtime(randomTime))
    return randomdate


print("random date =", getRandomdate("1/1/2020", "11/12/2024"))