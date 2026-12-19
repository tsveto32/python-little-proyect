# program's logic

# determine the welcome according to the date and time
from datetime import datetime

days_of_the_week = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}

months = {
    1: "January",
    2: "February",
    3: "March",
    4: "April",
    5: "May",
    6: "June",
    7: "July",
    8: "August",
    9: "September",
    10: "October",
    11: "November",
    12: "December"
}

def welcome_msg():
    now = datetime.now()
    
    what_time = now.hour
    time_of_day = "Morning" if what_time <= 12 else "Evening"

    day_number = now.day

    if day_number == 1 or day_number == 21 or day_number == 31:
        suffix_day = "st"
    elif day_number == 2 or day_number == 22:
        suffix_day = "nd"
    elif day_number == 3 or day_number == 23:
        suffix_day = "rd"
    else:
        suffix_day = "th"

    daytime_msg = f"Good {time_of_day}!"
    date_msg = f"Today is {days_of_the_week.get(now.isoweekday())} {now.day}{suffix_day} of {months.get(now.month)} {now.year}."
    time_msg = f"The time is: {now.hour}:{now.strftime("%M")}."
    message = f"{daytime_msg} {date_msg} {time_msg}"

    return message

print(welcome_msg())