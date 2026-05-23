"""
Unit tests for Weather App
"""
import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from weather_app import get_weather, announce_weather


class TestWeatherApp(unittest.TestCase):
    """Test cases for weather app functions"""
    
    @patch('weather_app.requests.get')
    def test_get_weather_success(self, mock_get):
        """Test successful weather data retrieval"""
        mock_response = MagicMock()
        mock_response.json.return_value = {
            'current': {'temp_c': 28.5},
            'location': {'name': 'Delhi', 'country': 'India'},
            'condition': {'text': 'Sunny'}
        }
        mock_get.return_value = mock_response
        
        result = get_weather('Delhi')
        self.assertIsNotNone(result)
        self.assertEqual(result['current']['temp_c'], 28.5)
    
    @patch.dict(os.environ, {}, clear=True)
    def test_get_weather_no_api_key(self):
        """Test weather retrieval without API key"""
        result = get_weather('Delhi')
        self.assertIsNone(result)
    
    @patch('weather_app.pyttsx3.init')
    def test_announce_weather(self, mock_init):
        """Test weather announcement"""
        mock_engine = MagicMock()
        mock_init.return_value = mock_engine
        
        announce_weather('Delhi', 28.5)
        
        mock_engine.setProperty.assert_called()
        mock_engine.say.assert_called()
        mock_engine.runAndWait.assert_called()


if __name__ == '__main__':
    unittest.main()
