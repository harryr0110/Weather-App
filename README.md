# Weather App

A command line interface weather app that displays the weather and temperature of a city/town name that is entered.

## Features
- Takes in a city/town name as a command line argument.
- Displays brief description weather of named location, along with temperature and "Feels like" temperature in degrees Celsius.

## Setup

1. Clone the repository
```bash
git clone https://github.com/harryr0110/weather-app.git
cd weather-app
```

2. Create a virtual environment and install dependencies
```bash
python -m venv venv
source venv/bin/activate
pip install requests python-dotenv
```

3. Get a free API key from [OpenWeatherMap](https://openweathermap.org)
4. Create a `.env` file in the project folder and place the key in the file like so:
```
API_KEY=your_api_key_here
```


## Usage
```bash
python weather.py Dublin,IE
```

Enter the city/town name as a command line argument.

## Example Output
```
What is the weather like in Dublin?
	Clouds
	 broken clouds
	Temperature: 14.85°C
	->Feels like: 13.96°C
```

