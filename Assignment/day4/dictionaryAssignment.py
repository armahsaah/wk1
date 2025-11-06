#1. Create a dictionary of five countries and their capitals. Write a function that takes a country name as input and returns its capital.
countries = [
    {
        "country": "Liberia",
        "capital": "Monrovia"
    },

    {
        "country": "united States",
        "capital": "Washington DC"
    },

    {
        "country": "Ghana",
        "capital": "Accra"
    },

    {
        "country": "Nigeria",
        "capital": "Abuja"
    },
    {
        "country": "China",
        "capital": "Beljin"
    }
]
def capital(countries):
    try:
        country = input(f"Please enter a country: ")
        print(f"The capital is: {countries[country]['capital']}")
    except:
        print("Invalid enrty")

capital(countries)





#