from datetime import datetime

def handle_task(task):
    if task == "time":
        return datetime.now().strftime("The time is %H:%M")
    elif task == "date":
        return datetime.now().strftime("Today's date is %d %B %Y")
