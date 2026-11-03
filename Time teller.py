from datetime import datetime


def show_time():
    now = datetime.now()
    hour = now.hour
    current_time= now.strftime("%I:%M %p")

    if hour<12:
       greeting = "good morning"

    elif 12<=hour<18:
       greeting = "good afternoon"

    else:
       greeting = "good night"

    msg= f"{greeting} the exact time is {curr>

    print(msg)


show_time()





