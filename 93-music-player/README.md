# 93 - Music Player

This terminal-based music player uses Pygame's mixer to play MP3 files and respond to playback commands.

## Setup

This example uses the `pygame-ce` dependency from [lesson 73](../73-alarm-clock/). From the repository root, install it with the Python interpreter selected in VS Code:

```powershell
python -m pip install -r .\73-alarm-clock\requirements.txt
```

If `python` refers to a different interpreter, use the selected interpreter's executable instead.

Create a `music` folder in the terminal's current working directory and add MP3 files you have permission to use. For example, when running from the repository root, use a `music` folder in the root. The program finds filenames ending in `.mp3`.

## `main.py`: playing music

- The program hides Pygame's startup message and initializes the audio mixer. It reports an error if initialization fails or the `music` folder is missing.
- It lists the MP3 files and asks for a song number, or `Q` to quit. Invalid selections produce a message.
- `play_music()` loads and plays the selected file. Enter `P` to pause, `R` to resume, or `S` to stop and return to the song list.
- If no MP3 files are found, the program prints a message but still displays the menu; enter `Q` to exit.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to run it. Use the integrated terminal to select a song and enter playback commands.

## Further reading

- [Pygame Community Edition documentation](https://pyga.me/docs/)
- [Pygame mixer music documentation](https://pyga.me/docs/ref/music.html)