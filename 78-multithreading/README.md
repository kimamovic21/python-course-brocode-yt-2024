# 78 - Multithreading

The built-in `threading` module lets a program run multiple tasks concurrently. In this example, the tasks spend most of their time waiting, so their delays can overlap.

## `main.py`: completing chores

- `walk_dog()` waits for eight seconds and prints a message using the supplied first and last names.
- `take_out_trash()` waits for two seconds, while `get_mail()` waits for four seconds. Each then prints its own message.
- Three `Thread` objects are created with their functions as `target`. The `args` tuple passes `"Scooby"` and `"Doo"` to `walk_dog()`.
- Calling `start()` begins each thread. Because the waiting periods overlap, the program normally takes roughly eight seconds rather than the sum of all three delays; actual timing depends on the system.
- Calling `join()` waits for each thread to finish before the main thread prints `All chores are complete!`. The order of individual messages depends on thread scheduling.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to run it. Chore messages appear in the integrated terminal, followed by the completion message after all threads finish.

## Further reading

- [Python documentation: `threading`](https://docs.python.org/3/library/threading.html)
- [Python documentation: thread objects](https://docs.python.org/3/library/threading.html#thread-objects)