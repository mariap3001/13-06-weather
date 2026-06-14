from dotenv import load_dotenv
import os
load_dotenv()

class Config:
    API_KEY = os.getenv("ENV_API_KEY")
    PLACE = os.getenv("ENV_PLACE")
    #sciezka pliku
    #silnik do excela
    #rodzaj bazy

    #.env -> chowam w tytm pliku klucze

    WEATHER_FILE = os.getenv("ENV_WEATHER_FILE")
