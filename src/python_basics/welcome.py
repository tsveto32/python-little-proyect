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

# This function gets the time of the day, to know how to welcome the user.
def get_time_of_day(daytime):

    if daytime >= 5 and daytime < 12:
        the_time_is = "Good morning!"
    elif daytime >= 12 and daytime < 18:
        the_time_is = "Good afternoon!"
    elif daytime >= 18 and daytime < 21:
        the_time_is = "Good evening!"
    else:
        the_time_is = "It's night time."

    return the_time_is

# This function gets the day, month and year and writes a message.
# !!! day_name gets the number to give the name of the week day --- day_number gets the number of the day in the month.
def get_date_message(day_name, day_number, month_number, current_year):
    # We get the date and write the message here.
    current_day = days_of_the_week.get(day_name)
    current_month = months.get(month_number)

    day_message = f"Today is {current_day}, {current_month} {day_number}, {current_year}"
    
    return day_message

# Main function.
def welcome_msg():
    # Only in this function we get the time because is the main one, and we need the time when this is running.
    now = datetime.now()

    # We call the functions here:
    what_time = get_time_of_day(now.hour)
    date_msg = get_date_message(now.isoweekday(), now.day, now.month, now.year)

    return f"{now.strftime('%H:%M')}\n{what_time}\n{date_msg}"

print(welcome_msg())
