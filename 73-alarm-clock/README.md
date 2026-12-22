# 73 - Alarm Clock

This example waits for a specified time and plays a short generated tone using `pygame`'s mixer. No audio file is needed.

## Setup

Install the lesson's dependency into the Python interpreter selected in VS Code:

```powershell
python -m pip install -r .\73-alarm-clock\requirements.txt
```

The dependency is `pygame-ce` (Pygame Community Edition), which supplies the `pygame` module and has a Windows package for Python 3.15.

## How it works

- The main guard asks for an alarm time in `HH:MM:SS` format and calls `set_alarm()`.
- The loop reads the current local time, prints it, and compares it with the requested time once per iteration.
- When the times match, `pygame.mixer` initializes a mono audio channel at 44,100 samples per second.
- The `array` and `math.sin()` create half a second of 16-bit samples for an 880 Hz tone. `pygame.mixer.Sound` plays those samples directly from memory, and the program waits while playback is busy.
- `time.sleep(1)` pauses the checks for roughly one second. The example uses exact time matching, so a delayed check can miss the requested second.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to run it in the integrated terminal. Enter a future time today, including seconds, such as `15:30:00`. Keep the program running until the alarm sounds.

## Original example

The original version below is kept for reference. It requires `my_music.mp3` in the current working directory. The current `main.py` generates a tone instead of requiring an MP3. The emoji markup in the original message is printed literally.

```python
import time
import datetime
import pygame

def set_alarm(alarm_time):
    print(f"Alarm set for {alarm_time}")
    sound_file = "my_music.mp3"
    is_running = True

    while is_running:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print(current_time)

        if current_time == alarm_time:
            print("WAKE UP! ![😴](https://www.youtube.com/s/gaming/emoji/7ff574f2/emoji_u1f634.png)")

            pygame.mixer.init()
            pygame.mixer.music.load(sound_file)
            pygame.mixer.music.play()

            while pygame.mixer.music.get_busy():
                time.sleep(1)

            is_running = False

        time.sleep(1)

if __name__ == "__main__":
    alarm_time = input("Enter the alarm time (HH:MM:SS): ")
    set_alarm(alarm_time)
```

## Further reading

- [Pygame Community Edition documentation](https://pyga.me/docs/)
- [Pygame mixer documentation](https://pyga.me/docs/ref/mixer.html)
- [Python documentation: `datetime`](https://docs.python.org/3/library/datetime.html)