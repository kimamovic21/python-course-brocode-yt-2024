# 41 - Scope Resolution

Scope determines where a variable can be accessed. When Python evaluates a name, it searches through the LEGB scopes in this order:

1. **Local** — the current function.
2. **Enclosing** — any enclosing function, from inner to outer.
3. **Global** — the current module.
4. **Built-in** — names provided by Python, such as `print`.

## `main.py`: examples of scope

- `func1()` and `func2()` each define a local variable named `x`. Each function has its own local scope, so their values do not interfere.
- `func3()` reads the global `x`, set to `100` in the module scope.
- `func4()` uses the `global` keyword to assign `200` to the module-level `x`; the following print shows the updated value.
- `outer()` defines a local `x`, and nested `inner()` reads it from the enclosing scope.
- The calls at the end run each example and print the resolved values.

The `global` keyword is needed when a function assigns to a module-level variable. Reading a global name does not require the keyword.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. You can also use the **Run Python File** button in the editor.

## Further reading

- [Python tutorial: scopes and namespaces](https://docs.python.org/3/tutorial/classes.html#python-scopes-and-namespaces)
- [Python FAQ: global and local variables](https://docs.python.org/3/faq/programming.html#what-are-the-rules-for-local-and-global-variables-in-python)
- [Python language reference: resolution of names](https://docs.python.org/3/reference/executionmodel.html#resolution-of-names)