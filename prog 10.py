class date:
    def __init__(self,a,b,c):
        self.d=a
        self.m=b
        self.y=c
    def day (self):
        print ("day=",self.d)
    def month (self):
        print("month=",self.m)
    def year (self):
        print("year=",self.y)
    def monthName (self):
        months=["unknown","January","February","March","April","May","June","July","August","September","October","November","December"]
        print("monthname=",months[self.m])
    def isLeapyear (self):
        if (self.y%4==0):
            print("it is leap year")
        else:
            print("it is not leap year")
d1=date(16,1,2028)
d1.day()
d1.month()
d1.year()
d1.monthName()
d1.isLeapyear()