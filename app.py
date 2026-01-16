import datetime

now = datetime.datetime.now()

def greet(conflict):

    return f"Hello, {conflict}!"

if __name__ == "__main__":

    user = "World"

    print(greet(user))