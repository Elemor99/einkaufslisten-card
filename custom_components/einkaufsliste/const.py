"""Konstanten für die Einkaufsliste."""

from __future__ import annotations

import json
from pathlib import Path

DOMAIN = "einkaufsliste"
# Version nur noch an EINER Stelle (manifest.json) – so kann sie nicht mehr vergessen werden
VERSION: str = json.loads((Path(__file__).parent / "manifest.json").read_text(encoding="utf-8"))["version"]

STORAGE_KEY = f"{DOMAIN}.data"
STORAGE_VERSION = 1
SAVE_DELAY = 1
PUSH_DELAY = 0.3  # Sekunden: schnelle Änderungen werden zu einem Paket an die Karten gebündelt

SIGNAL_UPDATED = f"{DOMAIN}_updated"
SIGNAL_COOKING = f"{DOMAIN}_cooking"  # Kochmodus hat umgeblättert (nur der Kochmodus-Sensor hört zu, die Karten bekommen kein Paket)
EVENT_ITEM_ADDED = f"{DOMAIN}_item_added"
EVENT_ITEM_BOUGHT = f"{DOMAIN}_item_bought"
EVENT_CLEANUP = f"{DOMAIN}_cleanup"
EVENT_TIMER = f"{DOMAIN}_timer_fertig"  # Kochtimer abgelaufen
EVENT_RECALL = f"{DOMAIN}_rueckruf"  # offizielle Warnung passt zu einem Einkauf

STATIC_URL = "/einkaufsliste_files"
APP_FILES_URL = "/einkaufsliste/files"  # dieselben Dateien noch einmal unter /einkaufsliste/ (Reverse Proxy: /einkaufsliste/* reicht)
CARD_FILENAME = "einkaufsliste-card.js"

# Optionen (Aufräumen)
CONF_CLEANUP_WEEKDAY = "cleanup_weekday"  # 0 = Montag ... 6 = Sonntag
CONF_CLEANUP_TIME = "cleanup_time"  # "HH:MM:SS"
CONF_MIN_AGE_DAYS = "min_age_days"
CONF_SIDEBAR = "sidebar"  # Eintrag in der Seitenleiste (Standard: aus)
PANEL_URL_PATH = "einkaufsliste"
PANEL_FILENAME = "einkaufsliste-panel.js"

DEFAULT_OPTIONS = {
    CONF_CLEANUP_WEEKDAY: 6,
    CONF_CLEANUP_TIME: "03:00:00",
    CONF_MIN_AGE_DAYS: 7,
    CONF_SIDEBAR: False,
}

WEEKDAYS_DE = [
    "Montag",
    "Dienstag",
    "Mittwoch",
    "Donnerstag",
    "Freitag",
    "Samstag",
    "Sonntag",
]

# Startwerte beim ersten Einrichten (alles später in der Karte änderbar)
DEFAULT_STORES = [
    ("Netto", "#f5c400"),
    ("Aldi", "#1f8fd6"),
    ("Lidl", "#2a4fa0"),
    ("Rewe", "#c8102e"),
    ("DM", "#7a3fa8"),
]

DEFAULT_CATEGORIES = [
    ("Obst & Gemüse"),
    ("Backwaren"),
    ("Kühlregal & Milch"),
    ("Fleisch & Wurst"),
    ("TK-Ware"),
    ("Vorrat & Konserven"),
    ("Süßes & Snacks"),
    ("Getränke"),
    ("Drogerie"),
    ("Haushalt"),
    ("Sonstiges"),
]

# 🌍 Dasselbe auf Englisch – wenn Home Assistant beim ersten Einrichten nicht auf Deutsch läuft
DEFAULT_STORES_EN = [
    ("Supermarket", "#1f8fd6"),
    ("Discounter", "#f5c400"),
    ("Drugstore", "#7a3fa8"),
]

DEFAULT_CATEGORIES_EN = [
    ("Fruit & vegetables"),
    ("Bakery"),
    ("Dairy & chilled"),
    ("Meat & fish"),
    ("Frozen"),
    ("Pantry & cans"),
    ("Sweets & snacks"),
    ("Drinks"),
    ("Drugstore"),
    ("Household"),
    ("Other"),
]

# Farben für die Kategorien (Streifen am Artikel), der Reihe nach vergeben
CATEGORY_COLORS = [
    "#43a047", "#ff9800", "#fdd835", "#e53935", "#29b6f6", "#8d6e63",
    "#ec407a", "#1e88e5", "#ab47bc", "#26a69a", "#9e9e9e",
]

HISTORY_LIMIT = 400
ERROR_LIMIT = 60  # so viele Fehlermeldungen merkt sich das Fehler-Protokoll höchstens
OFFER_OPEN_DAYS = 14  # Angebote ohne Enddatum gelten nach so vielen Tagen (ab Übernahme) als abgelaufen
PURCHASE_LIMIT = 20000  # so viele Einkäufe merkt sich das Protokoll höchstens

# Verlauf: wie lange er aufgehoben wird (Tage) und wie viele Einträge höchstens
LOG_DEFAULT_DAYS = 90
LOG_DAY_CHOICES = (7, 30, 90, 180, 365)
LOG_LIMIT = 5000

# Farben für Personen („für wen“) – jede Person bekommt automatisch eine eigene
PERSON_COLORS = ["#e53935", "#1e88e5", "#43a047", "#fb8c00", "#8e24aa", "#00897b", "#d81b60", "#6d4c41", "#3949ab", "#c0ca33"]

# so viele Fotos darf ein Produkt höchstens haben (Vorderseite, Rückseite, Regal …)
MAX_PHOTOS = 6

# Start-Liste der Rezept-Gruppen (Schlüssel -> (Name, Icon)); danach in Einstellungen änderbar, das Rezept-Icon kommt von der Gruppe
RECIPE_GROUPS = {
    "fisch": ("Fisch"),
    "fleisch": ("Fleisch"),
    "gefluegel": ("Geflügel"),
    "vegetarisch": ("Vegetarisch"),
    "nudeln": ("Nudeln & Reis"),
    "suppen": ("Suppen & Eintöpfe"),
    "salate": ("Salate"),
    "herzhaft": ("Pizza & Herzhaftes"),
    "gebaeck": ("Gebäck"),
    "kuchen": ("Kuchen & Torten"),
    "plaetzchen": ("Plätzchen"),
    "brot": ("Brot & Brötchen"),
    "desserts": ("Desserts"),
    "fruehstueck": ("Frühstück"),
    "sossen": ("Soßen & Dips"),
    "getraenke": ("Getränke"),
    "sonstiges": ("Sonstiges"),
}
RECIPE_GROUP_NAMES_EN = {
    "fisch": "Fish", "fleisch": "Meat", "gefluegel": "Poultry", "vegetarisch": "Vegetarian",
    "nudeln": "Pasta & rice", "suppen": "Soups & stews", "salate": "Salads", "herzhaft": "Pizza & savory",
    "gebaeck": "Pastries", "kuchen": "Cakes", "plaetzchen": "Cookies", "brot": "Bread & rolls",
    "desserts": "Desserts", "fruehstueck": "Breakfast", "sossen": "Sauces & dips", "getraenke": "Drinks",
    "sonstiges": "Other",
}
