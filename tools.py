import requests


# ============================================================
# 1. CALCULATOR
# ============================================================

def calculator(expression: str) -> str:
    """
    Calculate a mathematical expression.
    """

    try:

        allowed = "0123456789+-*/().% "

        if not all(char in allowed for char in expression):
            return "Error: Invalid mathematical expression."

        expression = expression.replace("%", "/100")

        result = eval(
            expression,
            {"__builtins__": {}},
            {}
        )

        return str(result)

    except Exception as e:

        return f"Calculator error: {e}"


# ============================================================
# 2. WEATHER
# ============================================================

def weather_lookup(city: str) -> str:
    """
    Get current weather for a city using Open-Meteo.
    """

    try:

        # ----------------------------------------------------
        # Find city coordinates
        # ----------------------------------------------------

        geocode_url = (
            "https://geocoding-api.open-meteo.com/v1/search"
        )

        geocode_params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        }

        response = requests.get(
            geocode_url,
            params=geocode_params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        if not data.get("results"):

            return (
                f"I couldn't find a location named "
                f"'{city}'."
            )


        location = data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]

        location_name = location.get(
            "name",
            city
        )

        country = location.get(
            "country",
            ""
        )


        # ----------------------------------------------------
        # Get weather
        # ----------------------------------------------------

        weather_url = (
            "https://api.open-meteo.com/v1/forecast"
        )

        weather_params = {

            "latitude": latitude,

            "longitude": longitude,

            "current": (
                "temperature_2m,"
                "relative_humidity_2m,"
                "weather_code,"
                "wind_speed_10m"
            ),

            "timezone": "auto"
        }


        response = requests.get(
            weather_url,
            params=weather_params,
            timeout=10
        )

        response.raise_for_status()

        weather_data = response.json()

        current = weather_data.get(
            "current"
        )


        if not current:

            return (
                f"No current weather data "
                f"was available for {city}."
            )


        temperature = current.get(
            "temperature_2m"
        )

        humidity = current.get(
            "relative_humidity_2m"
        )

        wind_speed = current.get(
            "wind_speed_10m"
        )

        weather_code = current.get(
            "weather_code"
        )


        description = weather_code_description(
            weather_code
        )


        return (
            f"Weather in {location_name}, {country}:\n"
            f"Condition: {description}\n"
            f"Temperature: {temperature}°C\n"
            f"Humidity: {humidity}%\n"
            f"Wind speed: {wind_speed} km/h"
        )


    except requests.exceptions.Timeout:

        return (
            "Weather service timed out. "
            "Please try again."
        )


    except requests.exceptions.RequestException as e:

        return f"Weather service error: {e}"


    except Exception as e:

        return f"Weather tool error: {e}"


# ============================================================
# WEATHER CODE DESCRIPTION
# ============================================================

def weather_code_description(code):

    weather_codes = {

        0: "Clear sky",

        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",

        45: "Fog",
        48: "Depositing rime fog",

        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",

        56: "Light freezing drizzle",
        57: "Dense freezing drizzle",

        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",

        66: "Light freezing rain",
        67: "Heavy freezing rain",

        71: "Slight snowfall",
        73: "Moderate snowfall",
        75: "Heavy snowfall",

        77: "Snow grains",

        80: "Slight rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",

        85: "Slight snow showers",
        86: "Heavy snow showers",

        95: "Thunderstorm",
        96: "Thunderstorm with slight hail",
        99: "Thunderstorm with heavy hail"
    }

    return weather_codes.get(
        code,
        "Unknown weather condition"
    )


# ============================================================
# 3. TEXT UTILITY
# ============================================================

def text_utility(
    text: str,
    operation: str
) -> str:
    """
    Perform operations on text.
    """

    try:

        if not text:

            return (
                "Error: Text cannot be empty."
            )


        operation = operation.lower().strip()


        if operation == "word_count":

            return (
                f"Word count: {len(text.split())}"
            )


        elif operation == "character_count":

            return (
                f"Character count: {len(text)}"
            )


        elif operation == "uppercase":

            return text.upper()


        elif operation == "lowercase":

            return text.lower()


        elif operation == "reverse":

            return text[::-1]


        else:

            return (
                "Unknown text operation. "
                "Supported operations: "
                "word_count, character_count, "
                "uppercase, lowercase, reverse."
            )


    except Exception as e:

        return f"Text utility error: {e}"


# ============================================================
# 4. CURRENCY CONVERTER
# ============================================================

def currency_converter(
    amount: float,
    from_currency: str,
    to_currency: str
) -> str:
    """
    Convert an amount between currencies using
    live exchange rates from Frankfurter.
    """

    try:

        # ----------------------------------------------------
        # Normalize currencies
        # ----------------------------------------------------

        from_currency = (
            from_currency
            .strip()
            .upper()
        )

        to_currency = (
            to_currency
            .strip()
            .upper()
        )


        # ----------------------------------------------------
        # Validate amount
        # ----------------------------------------------------

        if amount <= 0:

            return (
                "Amount must be greater than zero."
            )


        # ----------------------------------------------------
        # Same currency
        # ----------------------------------------------------

        if from_currency == to_currency:

            return (
                f"{amount:g} {from_currency} = "
                f"{amount:g} {to_currency}"
            )


        # ----------------------------------------------------
        # Frankfurter API
        # ----------------------------------------------------

        url = (
            "https://api.frankfurter.dev/v2/rate/"
            f"{from_currency}/{to_currency}"
        )


        response = requests.get(
            url,
            timeout=10
        )


        if response.status_code == 404:

            return (
                f"I couldn't find a valid exchange rate "
                f"for {from_currency} to {to_currency}."
            )


        response.raise_for_status()


        data = response.json()


        rate = data.get("rate")


        if rate is None:

            return (
                "The currency service returned "
                "an empty exchange rate."
            )


        # ----------------------------------------------------
        # Calculate conversion
        # ----------------------------------------------------

        converted = amount * rate


        date = data.get(
            "date",
            "latest available"
        )


        return (
            f"{amount:,.2f} {from_currency} = "
            f"{converted:,.2f} {to_currency}\n"
            f"Exchange rate: 1 {from_currency} = "
            f"{rate:,.6f} {to_currency}\n"
            f"Rate date: {date}"
        )


    except requests.exceptions.Timeout:

        return (
            "Currency service timed out. "
            "Please try again."
        )


    except requests.exceptions.RequestException as e:

        return (
            f"Currency service error: {e}"
        )


    except Exception as e:

        return (
            f"Currency converter error: {e}"
        )