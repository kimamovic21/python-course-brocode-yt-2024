import time

my_time = int(input("Enter the time in seconds: "))

while my_time <= 0:
    print("Please enter a positive number of seconds.")
    my_time = int(input("Enter the time in seconds: "))


def timer(duration_seconds):
    for remaining_seconds in range(duration_seconds, 0, -1):
        hours = remaining_seconds // 3600
        minutes = remaining_seconds // 60 % 60
        seconds = remaining_seconds % 60

        print(f"{hours:02d}:{minutes:02d}:{seconds:02d} remaining")
        print(f"Total seconds left: {remaining_seconds}")
        time.sleep(1)

    print("\nTime is up!")


timer(my_time)
