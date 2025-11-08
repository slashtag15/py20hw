import calendar

def display_months(year):
    cal = calendar.TextCalendar()
    for month in range(1, 13):
        print(cal.formatmonth(year, month))

display_months(int(input("enter a year:")))
