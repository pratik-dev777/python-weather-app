# Weather App

A simple Python application that fetches current weather information using the WeatherAPI and provides voice announcements.

## Features

- 🌍 Real-time weather data for any city
- 🔊 Text-to-speech weather announcements
- 📱 Simple command-line interface
- 🎯 Lightweight and easy to use

## Prerequisites

- Python 3.7+
- pip (Python package manager)

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/pratik-dev777/railway-project-webAPP.git
   cd weather-app
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate    # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   - Create a `.env` file in the project root
   - Add your WeatherAPI key:
     ```
     WEATHER_API_KEY=your_api_key_here
     ```

## Usage

```bash
python src/weather_app.py
```

When prompted, enter a city name and the app will:
1. Fetch current weather data
2. Display the temperature
3. Read the weather information aloud

## Example

```
Enter city name:
New Delhi
Current temperature: 32°C
The current temperature in New Delhi is 32 degree celsius
```

## API Key

This app uses [WeatherAPI.com](https://www.weatherapi.com/). You'll need a free API key to run the application.

1. Go to https://www.weatherapi.com/
2. Sign up for a free account
3. Get your API key from the dashboard
4. Add it to your `.env` file

## Configuration

Edit `config/config.example.json` to customize:
- Speech rate (130-200 is recommended)
- Volume level (0.0 - 1.0)
- Temperature unit (Celsius/Fahrenheit)

## Project Structure

```
weather-app/
├── src/                  # Source code
├── tests/               # Unit tests
├── config/              # Configuration files
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Dependencies

- `requests` - HTTP library for API calls
- `pyttsx3` - Text-to-speech library
- `python-dotenv` - Environment variable management

## Error Handling

The app handles:
- Invalid city names
- Network connection issues
- Missing API key
- TTS engine errors

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Author

Pratik Dev777

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

If you encounter any issues, please open an issue on GitHub.
