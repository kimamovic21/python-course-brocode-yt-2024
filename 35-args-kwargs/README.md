# 35 - Arbitrary Arguments: `*args` and `**kwargs`

This lesson shows how a function can accept a variable number of arguments. The `*args` parameter collects extra positional arguments into a tuple, while `**kwargs` collects extra keyword arguments into a dictionary. The names `args` and `kwargs` are conventions; the `*` and `**` syntax provides the behavior.

## `args.py`: variable positional arguments

- `add(*args)` receives any number of positional values. Inside the function, `args` is a tuple.
- The built-in `sum()` function returns the total of the tuple's values.
- The examples add different numbers of values. Calling `add()` with no values returns `0`.

## `kwargs.py`: variable keyword arguments

- `print_address(**kwargs)` gathers named arguments into a dictionary.
- The function prints the dictionary's type and loops through its key-value pairs.
- The two calls pass different sets of address details, demonstrating that each call can use its own keyword names and values.

## `another_way.py`: inspecting keyword arguments

- `show_kwargs_details(**kwargs)` receives the keyword arguments as a dictionary.
- It prints the keys, the values, and then each key-value pair separately.

## `shipping_labels.py`: combining `*args` and `**kwargs`

- `shipping_label(*args, **kwargs)` accepts positional name components and named address fields in one call.
- The positional values are printed as the recipient's name.
- The function includes the apartment number when `apt` is present and omits that part when it is not.
- The two calls demonstrate the optional apartment field.

## Run an example

Open any Python file in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. You can also use the **Run Python File** button in the editor.

## Further reading

- [Python tutorial: arbitrary argument lists](https://docs.python.org/3/tutorial/controlflow.html#arbitrary-argument-lists)
- [Python tutorial: unpacking argument lists](https://docs.python.org/3/tutorial/controlflow.html#unpacking-argument-lists)
- [Python documentation: built-in `sum()`](https://docs.python.org/3/library/functions.html#sum)