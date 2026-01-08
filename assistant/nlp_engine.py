from assistant.tasks import handle_task

def process_command(command):
    command = command.lower()

    if "hello" in command:
        return "Hello! How can I help you?"
    elif "time" in command:
        return handle_task("time")
    elif "date" in command:
        return handle_task("date")
    elif "exit" in command or "stop" in command:
        return "Goodbye!"
    else:
        return "Sorry, I am still learning that."
