# 61 - Decorators

A decorator is a callable that takes a function and returns a replacement or modified function. The `@decorator_name` syntax applies a decorator when the function is defined.

## `main.py`: stacking decorators

- `add_sprinkles(func)` and `add_fudge(func)` each create and return a `wrapper` function.
- Each wrapper prints an extra message and then calls the function it received, forwarding positional and keyword arguments with `*args` and `**kwargs`.
- The decorators above `get_ice_cream()` are applied from the bottom upward. This is equivalent to `get_ice_cream = add_sprinkles(add_fudge(get_ice_cream))`.
- Calling `get_ice_cream("vanilla")` therefore prints the sprinkles message, the fudge message, and the original ice cream message.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The decorator and function messages appear in the integrated terminal.

## Further reading

- [Python tutorial: decorators](https://docs.python.org/3/glossary.html#term-decorator)
- [Python FAQ: decorators](https://docs.python.org/3/faq/programming.html#what-is-a-decorator)
- [Python documentation: `functools.wraps`](https://docs.python.org/3/library/functools.html#functools.wraps)