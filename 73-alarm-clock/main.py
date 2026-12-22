import datetime
import math
import time
from array import array

import pygame


def set_alarm(alarm_time):
    print(f"Alarm set for {alarm_time}")
    is_running = True

    while is_running:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print(current_time)

        if current_time == alarm_time:
            print("WAKE UP! 😴")

            sample_rate = 44100
            pygame.mixer.init(frequency=sample_rate, size=-16, channels=1)
            samples = array(
                "h",
                (
                    int(12000 * math.sin(2 * math.pi * 880 * i / sample_rate))
                    for i in range(sample_rate // 2)
                ),
            )
            alarm_sound = pygame.mixer.Sound(buffer=samples)
            alarm_sound.play()

            while pygame.mixer.get_busy():
                time.sleep(1)

            is_running = False

        time.sleep(1)


if __name__ == "__main__":
    alarm_time = input("Enter the alarm time (HH:MM:SS): ")
    set_alarm(alarm_time)
