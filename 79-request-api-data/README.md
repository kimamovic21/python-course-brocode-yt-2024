# 79 - Requesting API Data

This lesson uses the `requests` package to retrieve Pokémon data from the public PokéAPI.

## Setup

Install the dependency using the Python interpreter selected in VS Code:

```powershell
python -m pip install -r .\79-request-api-data\requirements.txt
```

An internet connection is required to contact the API.

## `main.py`: looking up Pikachu

- `get_pokemon_info(name)` constructs a Pokémon URL and sends an HTTP GET request with `requests.get()`.
- If the response status is `200`, `response.json()` converts the JSON response into Python data and the function returns it.
- For other HTTP status codes, the function prints a failure message. Network errors are not handled by this example.
- The program requests `pikachu` and prints its capitalized name, ID, height, and weight when data is returned. PokéAPI reports height in decimetres and weight in hectograms.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to run it. The Pokémon details appear in the integrated terminal when the request succeeds.

## Further reading

- [Requests documentation](https://requests.readthedocs.io/en/latest/)
- [PokéAPI documentation](https://pokeapi.co/docs/v2)