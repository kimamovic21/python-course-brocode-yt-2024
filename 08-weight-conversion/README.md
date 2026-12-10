# 08 - Weight Conversion

This lesson contains a weight converter in `main1.py`. The `main.py` file is currently empty; use `main1.py` to run the example.

## How `main1.py` works

1. The program asks for a weight and converts the input to a floating-point number with `float()`.
2. It asks which unit the entered weight uses: `L` for pounds or `K` for kilograms. The response is converted to uppercase before it is checked, so lowercase `l` and `k` also work.
3. `kg_to_lb_factor` is calculated as `1000 / 453.6`, using the approximate number of grams in a pound.
4. If the input unit is `L`, the program divides by the factor to convert pounds to kilograms. If the input unit is `K`, it multiplies by the factor to convert kilograms to pounds.
5. Any other unit produces an invalid-unit message.

The program also prints the conversion factor before displaying the converted weight.

## Run the converter

Open `main1.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor. Enter the weight and unit in the integrated terminal when prompted.

Alternatively, from the repository root, run:

```powershell
python .\08-weight-conversion\main1.py
```

## Further reading

- [Python documentation: `input()`](https://docs.python.org/3/library/functions.html#input)
- [Python documentation: `float()`](https://docs.python.org/3/library/functions.html#float)
- [NIST: SI units and conversion factors](https://www.nist.gov/pml/owm/metric-si/si-units)