#!/usr/bin/env python3
"""Build the static pages of player.utopiaz.net (French and English).

Standard library only. Run from the repository root:

    python3 tools/build.py

Texts live in this file, one dictionary per language. Edit them, run the
script, commit the generated .html files. Nothing else to install.
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------------------
# Settings to fill in before going live
# ---------------------------------------------------------------------------
LEGAL_NAME = "Olivier.R - Utopiaz Le Lab"            # Seller name exactly as shown on the App Store
UPDATED = {"fr": "16 décembre 2026", "en": "December 16, 2026"}
LEGAL_UPDATED = {"fr": "24 décembre 2026", "en": "December 24, 2026"}   # Legal notice and terms of use
EMAIL = "developer@utopiaz.net"
GITHUB = "https://github.com/olivier-utopiaz/player"
DISCORD = "https://discord.gg/ZUdKePDbz9"
KOFI = "https://ko-fi.com/utopiazlelab"
APP_STORE = {"fr": "https://apps.apple.com/fr/app/player-utopiaz/id6849332993",   # iPhone and iPad app, live since December 2026
             "en": "https://apps.apple.com/app/player-utopiaz/id6849332993"}
MS_STORE = "https://apps.microsoft.com/detail/9MWGK5K09JQR"
SNAP_STORE = "https://snapcraft.io/utopiaz-player"
RELEASES = GITHUB + "/releases/latest"
DL = RELEASES + "/download/"   # Direct links to the assets of the latest release (built by the app's CI)
MAC_DOWNLOAD = DL + "Player-Mac.zip"
MAC_HELP = GITHUB + "#-installation-pas-à-pas"
WIN_ZIP = DL + "Player-Windows.zip"
APK = DL + "Player-Android.apk"
LINUX_FILES = [(".deb", DL + "Player-Linux-amd64.deb"), (".rpm", DL + "Player-Linux-x86_64.rpm"),
               ("AppImage", DL + "Player-Linux-x86_64.AppImage"), (".tar.gz", DL + "Player-Linux-x86_64.tar.gz")]
SITE = "https://player.utopiaz.net"

ICONS = {
    "alarm": '<path d="M12 21a8 8 0 1 0 0-16 8 8 0 0 0 0 16Z"/><path d="M12 9v4l2.5 2.5M5 3 2 6M19 3l3 3"/>',
    "timer": '<path d="M12 22a9 9 0 1 0 0-18 9 9 0 0 0 0 18ZM12 9v4M10 2h4"/>',
    "widget": '<rect x="3" y="3" width="7" height="7" rx="2"/><rect x="14" y="3" width="7" height="7" rx="2"/><rect x="3" y="14" width="18" height="7" rx="2"/>',
    "siri": '<path d="M12 3a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3Z"/><path d="M19 11a7 7 0 0 1-14 0M12 18v3"/>',
    "airplay": '<path d="M5 17H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-1"/><path d="m12 15 5 6H7l5-6Z"/>',
    "lyrics": '<path d="M4 6h10M4 12h10M4 18h6"/><circle cx="18" cy="16" r="3"/><path d="M21 16V5l-3 1"/>',
    "eq": '<path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"/>',
    "heart": '<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7Z"/>',
    "palette": '<circle cx="13.5" cy="6.5" r="1"/><circle cx="17.5" cy="10.5" r="1"/><circle cx="8.5" cy="7.5" r="1"/><circle cx="6.5" cy="12.5" r="1"/><path d="M12 2a10 10 0 0 0 0 20c1 0 1.7-.8 1.7-1.7 0-.4-.2-.8-.4-1.1-.3-.3-.4-.7-.4-1.1 0-.9.8-1.7 1.7-1.7h2A5.6 5.6 0 0 0 22 11c0-5-4.5-9-10-9Z"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="3"/><path d="m22 7-10 6L2 7"/>',
    "bug": '<path d="M8 2l1.9 1.9M16 2l-1.9 1.9M9 7.1V6a3 3 0 0 1 6 0v1.1"/><path d="M12 20c-3.3 0-6-2.7-6-6v-3a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v3c0 3.3-2.7 6-6 6ZM12 20v-9M6.5 9C4.6 8.8 3 7.1 3 5M6 13H2M3 21c0-2.1 1.7-3.9 3.8-4M20.97 5c0 2.1-1.6 3.8-3.5 4M22 13h-4M17.2 17c2.1.1 3.8 1.9 3.8 4"/>',
    "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L3 21l1.9-6.4A8 8 0 1 1 21 12Z"/>',
    "phone": '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/>',
    "tablet": '<rect x="4" y="2" width="16" height="20" rx="3"/><path d="M11 18h2"/>',
    "laptop": '<path d="M4 16V6a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v10M2 20h20l-2-4H4l-2 4Z"/>',
    "windows": '<path d="M3 5.5 10.5 4.5v7H3zM12 4.3 21 3v8.5h-9zM3 12.5h7.5v7L3 18.5zM12 12.5h9V21l-9-1.3z"/>',
    "linux": '<path d="M12 2c-2.5 0-4 2-4 5 0 2-1 3-2 5s-2 4-1 6 3 2 4 1h6c1 1 3 1 4-1s0-4-1-6-2-3-2-5c0-3-1.5-5-4-5Z"/><path d="M10 8h.01M14 8h.01M10.5 11c.9.6 2.1.6 3 0"/>',
    "android": '<path d="M5 16V10a7 7 0 0 1 14 0v6H5ZM8 4 6.5 2M16 4l1.5-2M9 8h.01M15 8h.01M8 16v4M16 16v4"/>',
    "code": '<path d="m16 18 6-6-6-6M8 6l-6 6 6 6"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "msstore": '<path fill="currentColor" stroke="none" d="M3 3h8.5v8.5H3zM12.5 3H21v8.5h-8.5zM3 12.5h8.5V21H3zM12.5 12.5H21V21h-8.5z"/>',
    "snap": '<path fill="currentColor" stroke="none" d="M3 2.5 13.2 7 9.4 11zM13.9 7.6l7.1 3.1-11.6 11.8zM9 11.8l-1.6 1.6L3 2.9z"/>',
    "coffee": '<path d="M17 8h1a4 4 0 0 1 0 8h-1M3 8h14v9a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4V8ZM6 2v2M10 2v2M14 2v2"/>',
    "download": '<path d="M12 3v12M7 10l5 5 5-5M4 21h16"/>',
    "check": '<path d="m5 12 5 5L20 7"/>',
    "moon": '<path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5Z"/>',
    "wifi_off": '<path d="M2 2l20 20M8.5 16.5a5 5 0 0 1 7 0M5 13a10 10 0 0 1 5.2-2.8M19 13a10 10 0 0 0-2.4-1.7M2 8.8a15 15 0 0 1 4.2-2.6M22 8.8A15 15 0 0 0 11 5M12 20h.01"/>',
    "keyboard": '<rect x="2" y="5" width="20" height="14" rx="3"/><path d="M6 9h.01M10 9h.01M14 9h.01M18 9h.01M7 15h10"/>',
    "mini": '<rect x="2" y="4" width="20" height="16" rx="3"/><rect x="11" y="12" width="8" height="5" rx="1.5"/>',
    "apple": '<path fill="currentColor" stroke="none" d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9-.8 0-2-.9-3.4-.9-1.7 0-3.3 1-4.2 2.6-1.8 3.1-.5 7.7 1.3 10.2.8 1.2 1.8 2.6 3.1 2.6 1.3-.1 1.7-.8 3.3-.8 1.5 0 1.9.8 3.3.8 1.4 0 2.2-1.3 3-2.5 1-1.4 1.3-2.7 1.4-2.8-.1 0-2.6-1-2.4-4.2ZM14 5c.7-.8 1.2-2 1-3.2-1 0-2.3.7-3 1.6-.7.7-1.2 1.9-1.1 3.1 1.2.1 2.3-.6 3.1-1.5Z"/>',
}


BRANDS = {
    "icloud": "M13.762 4.29a6.51 6.51 0 0 0-5.669 3.332 3.571 3.571 0 0 0-1.558-.36 3.571 3.571 0 0 0-3.516 3A4.918 4.918 0 0 0 0 14.796a4.918 4.918 0 0 0 4.92 4.914 4.93 4.93 0 0 0 .617-.045h14.42c2.305-.272 4.041-2.258 4.043-4.589v-.009a4.594 4.594 0 0 0-3.727-4.508 6.51 6.51 0 0 0-6.511-6.27z",
    "googledrive": "M12.01 1.485c-2.082 0-3.754.02-3.743.047.01.02 1.708 3.001 3.774 6.62l3.76 6.574h3.76c2.081 0 3.753-.02 3.742-.047-.005-.02-1.708-3.001-3.775-6.62l-3.76-6.574zm-4.76 1.73a789.828 789.861 0 0 0-3.63 6.319L0 15.868l1.89 3.298 1.885 3.297 3.62-6.335 3.618-6.33-1.88-3.287C8.1 4.704 7.255 3.22 7.25 3.214zm2.259 12.653-.203.348c-.114.198-.96 1.672-1.88 3.287a423.93 423.948 0 0 1-1.698 2.97c-.01.026 3.24.042 7.222.042h7.244l1.796-3.157c.992-1.734 1.85-3.23 1.906-3.323l.104-.167h-7.249z",
    "nextcloud": "M12.018 6.537c-2.5 0-4.6 1.712-5.241 4.015-.56-1.232-1.793-2.105-3.225-2.105A3.569 3.569 0 0 0 0 12a3.569 3.569 0 0 0 3.552 3.553c1.432 0 2.664-.874 3.224-2.106.641 2.304 2.742 4.016 5.242 4.016 2.487 0 4.576-1.693 5.231-3.977.569 1.21 1.783 2.067 3.198 2.067A3.568 3.568 0 0 0 24 12a3.569 3.569 0 0 0-3.553-3.553c-1.416 0-2.63.858-3.199 2.067-.654-2.284-2.743-3.978-5.23-3.977zm0 2.085c1.878 0 3.378 1.5 3.378 3.378 0 1.878-1.5 3.378-3.378 3.378A3.362 3.362 0 0 1 8.641 12c0-1.878 1.5-3.378 3.377-3.378zm-8.466 1.91c.822 0 1.467.645 1.467 1.468s-.644 1.467-1.467 1.468A1.452 1.452 0 0 1 2.085 12c0-.823.644-1.467 1.467-1.467zm16.895 0c.823 0 1.468.645 1.468 1.468s-.645 1.468-1.468 1.468A1.452 1.452 0 0 1 18.98 12c0-.823.644-1.467 1.467-1.467z",
    "plex": "M3.987 8.409c-.96 0-1.587.28-2.12.933v-.72H0v8.88s.038.018.127.037c.138.03.821.187 1.331-.249.441-.377.542-.814.542-1.318v-1.283c.533.573 1.147.813 2 .813 1.84 0 3.253-1.493 3.253-3.48 0-2.12-1.36-3.613-3.266-3.613Zm16.748 5.595.406.591c.391.614.894.906 1.492.908.621-.012 1.064-.562 1.226-.755 0 0-.307-.27-.686-.72-.517-.614-1.214-1.755-1.24-1.803l-1.198 1.779Zm-3.205-1.955c0-2.08-1.52-3.64-3.52-3.64s-3.467 1.587-3.467 3.573a3.48 3.48 0 0 0 3.507 3.52c1.413 0 2.626-.84 3.253-2.293h-2.04l-.093.093c-.427.4-.72.533-1.227.533-.787 0-1.373-.506-1.453-1.266h4.986c.04-.214.054-.307.054-.52Zm-7.671-.219c0 .769.11 1.701.868 2.722l.056.069c-.306.526-.742.88-1.248.88-.399 0-.814-.211-1.138-.579a2.177 2.177 0 0 1-.538-1.441V6.409H9.86l-.001 5.421Zm9.283 3.46h-2.39l2.247-3.332-2.247-3.335h2.39l2.248 3.335-2.248 3.332Zm1.593-1.286Zm-17.162-.342c-.933 0-1.68-.773-1.68-1.72s.76-1.666 1.68-1.666c.92 0 1.68.733 1.68 1.68 0 .946-.733 1.706-1.68 1.706Zm18.361-1.974L24 8.622h-2.391l-.87 1.293 1.195 1.773Zm-9.404-.466c.16-.706.72-1.133 1.493-1.133.773 0 1.373.467 1.507 1.133h-3Z",
    "bandcamp": "M0 18.75l7.437-13.5H24l-7.438 13.5H0z",
    # Drawn for this site (no official icon in Simple Icons): two overlapping clouds, and a disc on a server.
    "onedrive": "M10.2 6.6a5.4 5.4 0 0 1 9.4 2.6A4.1 4.1 0 0 1 24 13.1c0 .3 0 .6-.1.9H11.6l-.6-.4a5.7 5.7 0 0 0-3.4-1.1h-.4a5.3 5.3 0 0 1 3-5.9ZM7.6 13.6a4.9 4.9 0 0 1 4.6 3.2l.1.4h10.9a3 3 0 0 1-2.8 2.2H3.6A3.6 3.6 0 0 1 0 15.8a3.6 3.6 0 0 1 3.6-3.6c.4 0 .8.1 1.2.2a4.9 4.9 0 0 1 2.8-.8Z",
    "navidrome": "M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm0 6.5a3.5 3.5 0 1 1 0 7 3.5 3.5 0 0 1 0-7Zm0 2.3a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4ZM12 4.2a7.8 7.8 0 0 1 7.8 7.8h-1.6A6.2 6.2 0 0 0 12 5.8Z",
    "folder": "M2 6.5A2.5 2.5 0 0 1 4.5 4h4.6c.7 0 1.3.3 1.8.8L12.3 6.3h7.2A2.5 2.5 0 0 1 22 8.8v8.7a2.5 2.5 0 0 1-2.5 2.5h-15A2.5 2.5 0 0 1 2 17.5Z",
}
# Icons from Simple Icons (CC0, simpleicons.org); names and logos belong to their owners.
SOURCES = [("folder", "#f0435e"), ("icloud", "#3693f3"), ("onedrive", "#0078d4"), ("googledrive", "#34a853"),
           ("nextcloud", "#0082c9"), ("plex", "#ebaf00"), ("navidrome", "#0084ff"), ("bandcamp", "#1da0c3")]
SOURCE_NAMES = {"icloud": "iCloud Drive", "onedrive": "OneDrive", "googledrive": "Google Drive", "nextcloud": "Nextcloud",
                "plex": "Plex", "navidrome": "Navidrome", "bandcamp": "Bandcamp"}


def sources_row(t):
    tiles = ""
    for key, color in SOURCES:
        name = t["local_folder"] if key == "folder" else SOURCE_NAMES[key]
        tiles += (f'<li style="--brand:{color}"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="{BRANDS[key]}"/></svg>'
                  f'<span>{name}</span></li>')
    return f'<ul class="sources-row" aria-label="{t["sources_label"]}">{tiles}</ul>'


def icon(name, cls=""):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


# ---------------------------------------------------------------------------
# Texts
# ---------------------------------------------------------------------------
# Every claim below was checked against the app's code (olivier-utopiaz/player).
# Platform notes matter: Plex, AirPlay, Siri and widgets are Apple only; themes are
# not on iPhone/iPad; the iPhone/iPad app is on the App Store since December 2026.
SKINS = ["standard", "retro", "hifi", "cassette", "vinyl", "neon"]

T = {
    "fr": {
        "lang": "fr", "other": "en",
        "paths": {"home": "/", "privacy": "/confidentialite/", "support": "/assistance/", "legal": "/mentions-legales/", "terms": "/conditions-utilisation/", "404": "/404.html"},
        "nav": {"features": "Fonctions", "themes": "Thèmes", "privacy": "Vie privée", "support": "Assistance", "download": "Télécharger"},
        "skip": "Aller au contenu", "nav_label": "Navigation principale", "menu": "Menu", "top": "Revenir en haut", "lang_label": "Langue",
        "title": "Player : tes radios, tes podcasts et ta musique dans une seule app",
        "desc": "Player réunit plus de 50 000 radios, tes podcasts et ta musique dans une app gratuite, sans abonnement, sans publicité et sans pistage. iPhone, iPad, Mac, Windows, Linux et Android.",
        "launch": ("Nouveau", "Player est arrivé sur l'App Store"),
        "h1": "Tes radios, tes podcasts et ta musique dans une seule&nbsp;app.",
        "lead": "Une app gratuite, sans abonnement, sans publicité et sans pistage. Rien à créer, rien à payer&nbsp;: tu l'installes et tu écoutes.",
        "dial_note": "Plus de 50 000 stations, à chercher par nom, ville ou style.",
        "dial": ["Jazz", "Dakar", "Classique", "Montréal", "Reggae", "Lisbonne", "Info", "Berlin", "Soul", "Bruxelles", "Rock",
                 "Paris", "Électro", "Tokyo", "Folk", "Genève", "Hip-hop", "Rio", "Blues", "Séoul", "Pop", "Dublin", "Chanson", "Abidjan"],
        "dl": "Télécharger Player", "dl_for": "Télécharger pour {os}", "dl_all": "Toutes les plateformes",
        "dl_note": "Maintenant sur iPhone et iPad, et toujours sur Mac, Windows, Linux et Android.",
        "dl_ios": "Télécharger sur l'App Store",
        "hero_alts": ["Le grand lecteur de Player sous Windows 11, avec la pochette de la radio en cours", "Le mini lecteur de Player, avec un podcast en cours et la qualité du flux",
                      "Player sur iPhone : les radios favorites et les catégories"],
        "features": [
            {"key": "radios", "label": "Radio", "h2": "Le monde entier, en direct.",
             "p": "Cherche une station par nom, ville ou style parmi plus de 50 000. Le titre en cours s'affiche avec sa pochette, et un clic suffit pour le retrouver dans Spotify ou Apple Music.",
             "items": ["Une sélection prête dès le premier lancement", "Favoris en liste ou en grille, à réorganiser", "Logo de la station et qualité du flux"],
             "alts": ["Player sur Mac : les radios classées par catégorie", "Player sur iPhone : les radios favorites"]},
            {"key": "podcasts", "label": "Podcasts", "h2": "Tes podcasts, à ton rythme.",
             "p": "Abonne-toi depuis l'annuaire Apple Podcasts ou importe ton fichier OPML. Player retient où tu en es dans chaque épisode et te le propose dans Reprendre.",
             "items": ["Chapitres et vitesse de lecture", "Épisodes téléchargés pour l'écoute hors ligne", "Alertes de nouveaux épisodes"],
             "alts": ["Player sur iPhone : les podcasts à reprendre et les abonnements", "Le mini lecteur avec un épisode de podcast en cours"]},
            {"key": "albums", "label": "Albums", "h2": "Ta musique, où qu'elle soit.", "sub": "Sur ton poste, sur ton cloud...",
             "p": "Un dossier de ton appareil, iCloud Drive, OneDrive, Google Drive, Nextcloud, un serveur Navidrome ou Subsonic, tes achats Bandcamp. Player réunit ta bibliothèque, affiche la qualité réelle de chaque fichier et enchaîne les morceaux sans blanc.",
             "items": ["FLAC, bits et kHz affichés", "Pochettes et crédits retrouvés tout seuls", "Albums écoutables hors ligne"],
             "note": "Plex : sur Mac, iPhone et iPad. Sous Windows, Linux et Android, les clouds passent par leur dossier synchronisé.",
             "alts": ["Player sur iPhone : les albums classés par style"]},
            {"key": "ecoutes", "label": "Mes écoutes", "h2": "Tes écoutes, rien qu'à toi.",
             "p": "Ton temps d'écoute de l'année et le journal de chaque titre entendu à la radio, avec l'heure et la station. De quoi retrouver enfin ce morceau entendu ce matin.",
             "items": ["Ton année en musique", "Le journal des titres entendus", "Les artistes que tu suis"],
             "quote": "Les statistiques d'écoute sont destinées à l'utilisateur et ne sont pas transmises à des fins commerciales.",
             "alts": ["Player sous Linux : l'écran Mes écoutes", "Player sur iPhone : l'écran Mes écoutes"]},
            {"key": "reveil", "label": "Réveil et minuteur", "h2": "Du réveil à l'endormissement.",
             "p": "Le matin, ta radio préférée te réveille, les jours que tu choisis, avec un volume qui monte doucement. Le soir, le minuteur arrête la lecture au bout du temps choisi ou à la fin du morceau.",
             "items": ["Heure, jours, station et volume progressif", "Minuteur de 5 minutes à 2 heures", "Sur Mac, Player doit rester ouvert pour sonner"],
             "alts": ["Player sur Mac : le réglage du réveil en musique"]},
        ],
        "extras_h2": "Et tous les petits plus.",
        "extras": [("eq", "Égaliseur", "Avec ses préréglages.", "Partout"), ("lyrics", "Paroles synchronisées", "Ligne par ligne.", "Partout"),
                   ("mini", "Mini lecteur", "Toujours au premier plan.", "Mac, Windows, Linux"), ("wifi_off", "Hors ligne", "Albums et épisodes téléchargés.", "Partout"),
                   ("airplay", "AirPlay et Chromecast", "Le son sur tes enceintes.", "Mac"), ("widget", "Widgets et Siri", "Sur l'écran d'accueil.", "iPhone, iPad")],
        "themes_label": "Thèmes", "themes_h2": "Change de décor.",
        "themes_sub": "Six thèmes pour le grand lecteur, en clair ou en sombre, avec la couleur d'accent de ton choix. Sur Mac, Windows, Linux et Android.",
        "skins": {"standard": ("Player", "Le style d'origine, aux couleurs de la pochette."),
                  "retro": ("Rétro 2000", "Afficheur vert, spectre et liste de lecture, comme les lecteurs MP3 des années 2000."),
                  "hifi": ("Hi‑fi 80", "Façade alu, vumètres à aiguille et afficheur bleu."),
                  "cassette": ("Cassette", "Une cassette dont les bobines tournent pendant l'écoute."),
                  "vinyl": ("Vinyle", "Une platine, un disque qui tourne et son bras de lecture."),
                  "neon": ("Néon", "Sombre, rose et bleu électrique.")},
        "skin_alt": "Le grand lecteur de Player avec le thème {name}",
        "themes_note": "Captures de la version Linux. Les thèmes vont encore s'améliorer au fil des versions.",
        "day_h2": "Du matin au soir,<br>toujours là.",
        "scenes": [
            ("matin", "7 h 00", "Réveil en musique", "Ta station préférée te réveille, le volume monte en douceur.", "iphone-radios.jpg", "Player sur iPhone : les radios favorites"),
            ("bureau", "10 h 30", "Concentré au bureau", "Le mini lecteur reste dans un coin de l'écran pendant que tu travailles.", "mini-player.webp", "Le mini lecteur de Player"),
            ("trajet", "18 h 15", "Un podcast pour la route", "Les épisodes téléchargés s'écoutent même sans réseau.", "iphone-podcasts.jpg", "Player sur iPhone : les podcasts"),
            ("soir", "23 h 00", "Bonne nuit", "Le minuteur coupe le son au bout du temps choisi.", "mini-cassette.jpg", "Le mini lecteur avec le thème Cassette"),
        ],
        "photo_alts": {"matin": "Une personne se réveille et regarde son téléphone", "bureau": "Une personne travaille sur son ordinateur avec un casque, souriante",
                       "trajet": "Une personne écoute avec des écouteurs dans le train", "soir": "Une personne s'endort en musique"},
        "priv_h2": "Ce que tu écoutes ne regarde que toi.",
        "priv_p": "Player n'a pas de serveur et n'envoie rien à son éditeur. Pas de compte, pas de publicité, pas de mesure d'audience.",
        "priv_list": ["Gratuit, sans abonnement ni achat intégré", "Aucun compte à créer", "Aucune publicité, aucun traceur",
                      "Tes identifiants de serveur restent dans le trousseau de ton système", "Tes écoutes restent sur l'appareil où tu les as faites"],
        "priv_link": "Lire la politique de confidentialité",
        "dl_h2": "Choisis ta plateforme.",
        "dl_sub": "Player est gratuit partout. Il est encore en bêta et s'améliore à chaque version.",
        "dl_detected": "Ton appareil",
        "platforms": {
            "windows": ("Windows", "Windows 10 et 11", "Microsoft Store", [("Version portable (.zip)", "WIN_ZIP")]),
            "mac": ("Mac", "macOS 14 ou plus", "Télécharger pour Mac (.zip)", [("Aide à l'installation", "MAC_HELP")]),
            "linux": ("Linux", "Ubuntu, Mint, Fedora, Debian...", "Snap Store", "LINUX"),
            "android": ("Android", "Fichier APK à installer", "Télécharger l'APK", []),
            "ios": ("iPhone et iPad", "iOS et iPadOS 17 ou plus", "Télécharger sur l'App Store", []),
        },
        "mac_note": "L'app n'est pas encore signée par Apple : au premier lancement, autorise-la dans Réglages Système › Confidentialité et sécurité.",
        "ios_new": "Nouveau",
        "all_versions": "Toutes les versions et le code source sur GitHub",
        "kofi_h2": "Gratuit pour tous,<br>grâce à toi.",
        "kofi_p": "Player n'a ni publicité, ni abonnement, ni données à revendre. Il vit grâce à celles et ceux qui l'aiment. Un café de temps en temps aide à payer les comptes développeur Apple et Microsoft, et à garder du temps pour les prochaines nouveautés.",
        "kofi_btn": "Offrir un café sur Ko-fi", "kofi_note": "Sans compte, en quelques secondes. Merci ❤️",
        "kofi_alt": "Un groupe d'amis écoute de la musique autour d'une guitare lors d'un pique-nique",
        "oss_h3": "Libre et ouvert.", "oss_p": "Player est un logiciel libre sous licence GNU GPL v3. Tout son code est public : tu peux le lire, le vérifier, l'améliorer.",
        "oss_btn": "Voir le code sur GitHub",
        "final_h2": "Prêt à écouter ?", "final_p": "Gratuit, sans compte, sans publicité.",
        "footer_tag": "Tes radios, tes podcasts et ta musique dans une seule app.",
        "f_app": "Player", "f_help": "Aide", "f_more": "Utopiaz",
        "f_links": {"features": "Fonctions", "download": "Télécharger", "source": "Code source", "support": "Assistance", "privacy": "Confidentialité",
                    "legal": "Mentions légales", "terms": "Conditions d'utilisation", "discord": "Discord", "kofi": "Soutenir Player", "blog": "utopiaz.net"},
        "f_copy": "© 2026 Utopiaz. Logiciel libre sous licence GNU GPL v3.",
        "f_apple": "Apple, iPhone, iPad, Mac, AirPlay et Siri sont des marques d'Apple Inc. Windows et Microsoft Store sont des marques de Microsoft.",
        "placeholder": "[nom légal à compléter]",
        "local_folder": "Dossier local", "sources_label": "Sources de musique prises en charge",
    },
    "en": {
        "lang": "en", "other": "fr",
        "paths": {"home": "/en/", "privacy": "/en/privacy/", "support": "/en/support/", "legal": "/en/legal/", "terms": "/en/terms/", "404": "/404.html"},
        "nav": {"features": "Features", "themes": "Themes", "privacy": "Privacy", "support": "Support", "download": "Download"},
        "skip": "Skip to content", "nav_label": "Main navigation", "menu": "Menu", "top": "Back to top", "lang_label": "Language",
        "title": "Player: your radio stations, podcasts and music in one app",
        "desc": "Player brings more than 50,000 radio stations, your podcasts and your music together in one free app, with no subscription, no ads and no tracking. iPhone, iPad, Mac, Windows, Linux and Android.",
        "launch": ("New", "Player is now on the App Store"),
        "h1": "Your radio stations, podcasts and music in one&nbsp;app.",
        "lead": "A free app with no subscription, no ads and no tracking. No account, nothing to pay: install it and listen.",
        "dial_note": "More than 50,000 stations to search by name, city or style.",
        "dial": ["Jazz", "Dakar", "Classical", "Montreal", "Reggae", "Lisbon", "News", "Berlin", "Soul", "Brussels", "Rock",
                 "Paris", "Electronic", "Tokyo", "Folk", "Geneva", "Hip-hop", "Rio", "Blues", "Seoul", "Pop", "Dublin", "Country", "Abidjan"],
        "dl": "Download Player", "dl_for": "Download for {os}", "dl_all": "All platforms",
        "dl_note": "Now on iPhone and iPad, and still on Mac, Windows, Linux and Android.",
        "dl_ios": "Download on the App Store",
        "hero_alts": ["Player's large player on Windows 11, with the artwork of the station playing", "Player's mini player, with a podcast playing and the stream quality",
                      "Player on iPhone: favorite stations and categories"],
        "features": [
            {"key": "radios", "label": "Radio", "h2": "The whole world, live.",
             "p": "Search more than 50,000 stations by name, city or style. The current song shows up with its artwork, and one click finds it in Spotify or Apple Music.",
             "items": ["A selection ready on first launch", "Favorites as a list or a grid, in your order", "Station logo and stream quality"],
             "alts": ["Player on Mac: stations sorted by category", "Player on iPhone: favorite stations"]},
            {"key": "podcasts", "label": "Podcasts", "h2": "Your podcasts, at your pace.",
             "p": "Subscribe from the Apple Podcasts directory or import your OPML file. Player remembers where you are in each episode and offers it in Resume.",
             "items": ["Chapters and playback speed", "Downloaded episodes for offline listening", "New episode alerts"],
             "alts": ["Player on iPhone: podcasts to resume and subscriptions", "The mini player with a podcast episode playing"]},
            {"key": "albums", "label": "Albums", "h2": "Your music, wherever it lives.", "sub": "On your computer, in your cloud...",
             "p": "A folder on your device, iCloud Drive, OneDrive, Google Drive, Nextcloud, a Navidrome or Subsonic server, your Bandcamp purchases. Player gathers your library, shows the real quality of every file and plays it gapless.",
             "items": ["FLAC, bits and kHz shown", "Artwork and credits found for you", "Albums available offline"],
             "note": "Plex: on Mac, iPhone and iPad. On Windows, Linux and Android, clouds go through their synced folder.",
             "alts": ["Player on iPhone: albums sorted by style"]},
            {"key": "ecoutes", "label": "My Listening", "h2": "Your listening, yours alone.",
             "p": "Your listening time for the year and a log of every song heard on the radio, with the time and the station. At last, a way to find that song you heard this morning.",
             "items": ["Your year in music", "A log of the songs you heard", "The artists you follow"],
             "quote": "Listening statistics are meant for you and are not shared for commercial purposes.",
             "alts": ["Player on Linux: the My Listening screen", "Player on iPhone: the My Listening screen"]},
            {"key": "reveil", "label": "Alarm and sleep timer", "h2": "From waking up to drifting off.",
             "p": "In the morning, your favorite station wakes you up on the days you pick, with a gentle volume ramp. At night, the sleep timer stops playback after the time you chose or at the end of the song.",
             "items": ["Time, days, station and volume ramp", "Sleep timer from 5 minutes to 2 hours", "On Mac, Player must stay open to ring"],
             "alts": ["Player on Mac: setting the music alarm"]},
        ],
        "extras_h2": "And all the little extras.",
        "extras": [("eq", "Equalizer", "With presets.", "Everywhere"), ("lyrics", "Synced lyrics", "Line by line.", "Everywhere"),
                   ("mini", "Mini player", "Always on top.", "Mac, Windows, Linux"), ("wifi_off", "Offline", "Downloaded albums and episodes.", "Everywhere"),
                   ("airplay", "AirPlay and Chromecast", "Sound on your speakers.", "Mac"), ("widget", "Widgets and Siri", "On the Home Screen.", "iPhone, iPad")],
        "themes_label": "Themes", "themes_h2": "Change the scenery.",
        "themes_sub": "Six themes for the large player, light or dark, with the accent color of your choice. On Mac, Windows, Linux and Android.",
        "skins": {"standard": ("Player", "The original style, in the colors of the artwork."),
                  "retro": ("Retro 2000", "Green display, spectrum and playlist, like the MP3 players of the 2000s."),
                  "hifi": ("Hi‑fi 80", "Brushed aluminium, needle VU meters and a blue display."),
                  "cassette": ("Cassette", "A cassette whose reels turn while you listen."),
                  "vinyl": ("Vinyl", "A turntable, a spinning record and its tonearm."),
                  "neon": ("Neon", "Dark, pink and electric blue.")},
        "skin_alt": "Player's large player with the {name} theme",
        "themes_note": "Screenshots from the Linux version. The themes will keep getting better with each release.",
        "day_h2": "From morning to night,<br>always there.",
        "scenes": [
            ("matin", "7:00 AM", "Wake up to music", "Your favorite station wakes you up as the volume gently rises.", "iphone-radios.jpg", "Player on iPhone: favorite stations"),
            ("bureau", "10:30 AM", "Focused at work", "The mini player sits in a corner of your screen while you work.", "mini-player.webp", "Player's mini player"),
            ("trajet", "6:15 PM", "A podcast for the road", "Downloaded episodes play even without a connection.", "iphone-podcasts.jpg", "Player on iPhone: podcasts"),
            ("soir", "11:00 PM", "Good night", "The sleep timer stops the sound after the time you chose.", "mini-cassette.jpg", "The mini player with the Cassette theme"),
        ],
        "photo_alts": {"matin": "A person wakes up and looks at their phone", "bureau": "A person works at their computer with headphones, smiling",
                       "trajet": "A person listens with earbuds on the train", "soir": "A person falls asleep to music"},
        "priv_h2": "What you listen to is nobody's business.",
        "priv_p": "Player has no server and sends nothing to its publisher. No account, no ads, no audience measurement.",
        "priv_list": ["Free, no subscription, no in-app purchase", "No account to create", "No ads, no trackers",
                      "Your server credentials stay in your system's keychain", "Your listening stays on the device where it happened"],
        "priv_link": "Read the privacy policy",
        "dl_h2": "Pick your platform.",
        "dl_sub": "Player is free everywhere. It is still in beta and gets better with every release.",
        "dl_detected": "Your device",
        "platforms": {
            "windows": ("Windows", "Windows 10 and 11", "Microsoft Store", [("Portable version (.zip)", "WIN_ZIP")]),
            "mac": ("Mac", "macOS 14 or later", "Download for Mac (.zip)", [("Installation help", "MAC_HELP")]),
            "linux": ("Linux", "Ubuntu, Mint, Fedora, Debian...", "Snap Store", "LINUX"),
            "android": ("Android", "APK file to install", "Download the APK", []),
            "ios": ("iPhone and iPad", "iOS and iPadOS 17 or later", "Download on the App Store", []),
        },
        "mac_note": "The app is not signed by Apple yet: on first launch, allow it in System Settings › Privacy & Security.",
        "ios_new": "New",
        "all_versions": "All releases and the source code on GitHub",
        "kofi_h2": "Free for everyone,<br>thanks to you.",
        "kofi_p": "Player has no ads, no subscription and no data to sell. It lives thanks to the people who love it. A coffee now and then helps pay for the Apple and Microsoft developer accounts, and keeps time free for what comes next.",
        "kofi_btn": "Buy a coffee on Ko-fi", "kofi_note": "No account needed, takes seconds. Thank you ❤️",
        "kofi_alt": "A group of friends listens to music around a guitar at a picnic",
        "oss_h3": "Free and open.", "oss_p": "Player is free software under the GNU GPL v3. All of its code is public: you can read it, check it, improve it.",
        "oss_btn": "See the code on GitHub",
        "final_h2": "Ready to listen?", "final_p": "Free, no account, no ads.",
        "footer_tag": "Your radio stations, podcasts and music in one app.",
        "f_app": "Player", "f_help": "Help", "f_more": "Utopiaz",
        "f_links": {"features": "Features", "download": "Download", "source": "Source code", "support": "Support", "privacy": "Privacy",
                    "legal": "Legal notice", "terms": "Terms of use", "discord": "Discord", "kofi": "Support Player", "blog": "utopiaz.net"},
        "f_copy": "© 2026 Utopiaz. Free software under the GNU GPL v3.",
        "f_apple": "Apple, iPhone, iPad, Mac, AirPlay and Siri are trademarks of Apple Inc. Windows and Microsoft Store are trademarks of Microsoft.",
        "placeholder": "[legal name to fill in]",
        "local_folder": "Local folder", "sources_label": "Supported music sources",
    },
}
LINKS = {"WIN_ZIP": WIN_ZIP, "MAC_HELP": MAC_HELP}
PRIMARY = {"windows": MS_STORE, "mac": MAC_DOWNLOAD, "linux": SNAP_STORE, "android": APK}
PLATFORM_ICON = {"windows": "windows", "mac": "laptop", "linux": "linux", "android": "android", "ios": "phone"}


def legal_name(t):
    return escape(LEGAL_NAME) if LEGAL_NAME else f'<span class="placeholder">{t["placeholder"]}</span>'


# ---------------------------------------------------------------------------
# Shared layout
# ---------------------------------------------------------------------------
def asset_version(rel):
    """Short content hash so browsers fetch the new CSS/JS after each publish."""
    import hashlib
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()[:10]


OG_ALT = {
    "fr": "Player sur ordinateur et sur iPhone, avec le titre : Toute ta musique. Dans une seule app.",
    "en": "Player on a computer and on iPhone, with the headline: All your music. In one single app.",
}
OG_LOCALE = {"fr": "fr_FR", "en": "en_GB"}


def json_ld(t):
    import json
    data = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": "Player",
        "url": SITE + t["paths"]["home"],
        "description": t["desc"],
        "applicationCategory": "MultimediaApplication",
        "operatingSystem": "iOS, iPadOS, macOS, Windows, Linux, Android",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
        "image": SITE + "/assets/img/og.jpg",
        "inLanguage": ["fr", "en"],
        "downloadUrl": RELEASES,
    }
    # "</" can never appear inside the script: escape the slash.
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def head(t, title, desc, key):
    alt = T[t["other"]]
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="theme-color" content="#0c0e15">
<meta name="color-scheme" content="dark">
<link rel="canonical" href="{SITE}{t['paths'][key]}">
<link rel="alternate" hreflang="{t['lang']}" href="{SITE}{t['paths'][key]}">
<link rel="alternate" hreflang="{alt['lang']}" href="{SITE}{alt['paths'][key]}">
<link rel="alternate" hreflang="x-default" href="{SITE}{T['fr']['paths'][key]}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Player">
<meta property="og:locale" content="{OG_LOCALE[t['lang']]}">
<meta property="og:locale:alternate" content="{OG_LOCALE[alt['lang']]}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{SITE}{t['paths'][key]}">
<meta property="og:image" content="{SITE}/assets/img/og.jpg?v={asset_version('assets/img/og.jpg')}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{escape(OG_ALT[t['lang']])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{escape(title)}">
<meta name="twitter:description" content="{escape(desc)}">
<meta name="twitter:image" content="{SITE}/assets/img/og.jpg?v={asset_version('assets/img/og.jpg')}">
<meta name="twitter:image:alt" content="{escape(OG_ALT[t['lang']])}">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/img/favicon-32.png">
<link rel="icon" type="image/png" sizes="64x64" href="/assets/img/favicon-64.png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/open-sauce-two-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/open-sauce-two-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css?v={asset_version('assets/css/site.css')}">
<script src="/assets/js/site.js?v={asset_version('assets/js/site.js')}" defer></script>{json_ld(t) if key == 'home' else ''}
</head>"""


FLAGS = {
    "fr": '<svg viewBox="0 0 3 2" aria-hidden="true"><path fill="#0055a4" d="M0 0h1v2H0z"/><path fill="#fff" d="M1 0h1v2H1z"/><path fill="#ef4135" d="M2 0h1v2H2z"/></svg>',
    "en": '<svg viewBox="0 0 60 40" aria-hidden="true"><clipPath id="uk"><path d="M0 0h60v40H0z"/></clipPath><g clip-path="url(#uk)"><path fill="#012169" d="M0 0h60v40H0z"/><path stroke="#fff" stroke-width="8" d="m0 0 60 40m0-40L0 40"/><path stroke="#c8102e" stroke-width="3" d="m0 0 60 40m0-40L0 40"/><path stroke="#fff" stroke-width="12" d="M30 0v40M0 20h60"/><path stroke="#c8102e" stroke-width="7" d="M30 0v40M0 20h60"/></g></svg>',
}


def lang_switch(t, key):
    out = []
    for code, name in (("fr", "Français"), ("en", "English")):
        active = code == t["lang"]
        cur = ' aria-current="true"' if active else ""
        out.append(f'<a class="flag{" on" if active else ""}" href="{T[code]["paths"][key]}" hreflang="{code}" lang="{code}" title="{name}" aria-label="{name}"{cur}>{FLAGS[code]}</a>')
    return f'<span class="langs" role="group" aria-label="{t["lang_label"]}">{"".join(out)}</span>'


def header(t, key):
    n, p = t["nav"], t["paths"]
    home = p["home"]
    cur = lambda k: ' aria-current="page"' if k == key else ""
    return f"""<a class="skip" href="#contenu">{t['skip']}</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{home}"><img src="/assets/img/favicon-64.png" alt="" width="28" height="28">Player</a>
    <button class="menu-toggle" aria-expanded="false" aria-controls="nav" aria-label="{t['menu']}"><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="{t['nav_label']}">
      <a href="{home}#fonctions">{n['features']}</a>
      <a href="{home}#themes">{n['themes']}</a>
      <a href="{p['privacy']}"{cur('privacy')}>{n['privacy']}</a>
      <a href="{p['support']}"{cur('support')}>{n['support']}</a>
      {lang_switch(t, key)}
      <a class="btn btn-primary btn-small" href="{home}#telecharger">{n['download']}</a>
    </nav>
  </div>
</header>"""


def footer(t):
    p, f = t["paths"], t["f_links"]
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-brand">
      <a class="brand" href="{p['home']}"><img src="/assets/img/favicon-64.png" alt="" width="28" height="28">Player</a>
      <p>{t['footer_tag']}</p>
    </div>
    <div>
      <h2>{t['f_app']}</h2>
      <ul>
        <li><a href="{p['home']}#fonctions">{f['features']}</a></li>
        <li><a href="{p['home']}#telecharger">{f['download']}</a></li>
        <li><a href="{GITHUB}">{f['source']}</a></li>
      </ul>
    </div>
    <div>
      <h2>{t['f_help']}</h2>
      <ul>
        <li><a href="{p['support']}">{f['support']}</a></li>
        <li><a href="{p['privacy']}">{f['privacy']}</a></li>
        <li><a href="{p['legal']}">{f['legal']}</a></li>
        <li><a href="{p['terms']}">{f['terms']}</a></li>
      </ul>
    </div>
    <div>
      <h2>{t['f_more']}</h2>
      <ul>
        <li><a href="{DISCORD}">{f['discord']}</a></li>
        <li><a href="{KOFI}">{f['kofi']}</a></li>
        <li><a href="https://utopiaz.net">{f['blog']}</a></li>
      </ul>
    </div>
    <div class="legal"><span>{t['f_copy']}</span><span>{t['f_apple']}</span></div>
  </div>
</footer>
<a class="vinyl-top" href="#contenu" aria-label="{t['top']}" title="{t['top']}"><span class="vinyl-label"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span></a>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Home page
# ---------------------------------------------------------------------------
def phone(src, alt, cls="", lazy=True):
    """A real iPhone screenshot in a drawn iPhone: titanium edge, black bezel, status bar and Dynamic Island.
    The screenshots start below the status bar, so the bar is drawn here (time and icons only)."""
    load = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return (f'<div class="phone {cls}"><div class="device"><i class="key k1"></i><i class="key k2"></i><i class="key k3"></i><i class="key k4"></i>'
            f'<div class="screen"><div class="statusbar" aria-hidden="true"><b>9:41</b><i class="island"></i>{STATUS_ICONS}</div>'
            f'<img src="/assets/shots/{src}" alt="{escape(alt)}" width="642" height="1334"{load}></div></div></div>')


STATUS_ICONS = ('<svg viewBox="0 0 66 12"><g fill="currentColor"><rect x="0" y="8" width="3" height="4" rx=".8"/><rect x="4.5" y="6" width="3" height="6" rx=".8"/>'
                '<rect x="9" y="3.5" width="3" height="8.5" rx=".8"/><rect x="13.5" y="1" width="3" height="11" rx=".8"/>'
                '<path d="M29 2.2a10 10 0 0 1 7 2.8l1.3-1.3A11.8 11.8 0 0 0 29 .4a11.8 11.8 0 0 0-8.3 3.3L22 5a10 10 0 0 1 7-2.8Zm0 3.6a6.4 6.4 0 0 1 4.5 1.8l1.3-1.3A8.2 8.2 0 0 0 29 4a8.2 8.2 0 0 0-5.8 2.3l1.3 1.3A6.4 6.4 0 0 1 29 5.8Zm0 3.6c.8 0 1.5.3 2 .8L29 12l-2-1.8c.5-.5 1.2-.8 2-.8Z"/>'
                '<rect x="42" y="1" width="21" height="10" rx="3" fill="none" stroke="currentColor" stroke-opacity=".4"/><rect x="44" y="3" width="15" height="6" rx="1.6"/>'
                '<path d="M64.2 4.2v3.6c.8-.3 1.3-1 1.3-1.8s-.5-1.5-1.3-1.8Z" opacity=".45"/></g></svg>')


def window(src, alt, w, h, cls="", lazy=True):
    load = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<div class="window {cls}"><img src="/assets/shots/{src}" alt="{escape(alt)}" width="{w}" height="{h}"{load}></div>'


def download_button(t, cls=""):
    """Generic button; site.js swaps the label and link for the visitor's system (data-os-links)."""
    oses = {"windows": ("Windows", MS_STORE), "mac": ("Mac", MAC_DOWNLOAD), "linux": ("Linux", SNAP_STORE), "android": ("Android", APK)}
    data = ";".join(f"{k}|{t['dl_for'].format(os=n)}|{u}" for k, (n, u) in oses.items())
    data += f";ios|{t['dl_ios']}|{APP_STORE[t['lang']]}"
    return (f'<a class="btn btn-primary btn-large {cls}" href="#telecharger" data-os-links="{escape(data)}">'
            f'{icon("download")}<span data-os-label>{t["dl"]}</span></a>')


def feature_media(t, f):
    k, a = f["key"], f["alts"]
    if k == "radios":
        return window("mac-radios.jpg", a[0], 1400, 908, "w-main") + phone("iphone-radios.jpg", a[1], "p-side")
    if k == "podcasts":
        return phone("iphone-podcasts.jpg", a[0], "p-main") + window("mini-player.webp", a[1], 420, 112, "w-mini")
    if k == "albums":
        return phone("iphone-albums.jpg", a[0], "p-main") + sources_row(t)
    if k == "ecoutes":
        return window("linux-mes-ecoutes.jpg", a[0], 1190, 853, "w-main") + phone("iphone-ecoutes.jpg", a[1], "p-side")
    return window("mac-reveil.jpg", a[0], 1400, 910, "w-main")


DIAL_TARGET = 11  # index of the label the needle lands on ("Paris")


def dial(t):
    """The tuning dial under the hero text: a band of styles and cities, a red needle that tunes in
    once on load. Decoration (aria-hidden); the sentence beside it carries the information."""
    on = ' class="on"'
    labels = "".join(f'<span{on if i == DIAL_TARGET else ""}>{x}</span>' for i, x in enumerate(t["dial"]))
    return (f'<div class="dial-wrap"><p class="wrap dial-note">{t["dial_note"]}</p>'
            f'<div class="dial" aria-hidden="true" style="--k:{DIAL_TARGET}"><div class="dial-track">{labels}</div><i class="needle"></i></div></div>')


def scrub(text, tag="h2"):
    """A heading whose words light up one by one while it scrolls into place (see .scrub in site.css).
    The words stay plain text, so screen readers read the sentence as usual."""
    words = text.split(" ")
    spans = " ".join(f'<span style="--i:{i}">{w}</span>' for i, w in enumerate(words))
    return f'<{tag} class="scrub" data-scroll style="--n:{len(words)}">{spans}</{tag}>'


def equalizer(n=32):
    """Decorative spectrum bars (aria-hidden). Pure CSS animation, deterministic values."""
    bars = ""
    for i in range(n):
        x = i / (n - 1)
        rest = 0.25 + 0.55 * (1 - x) ** 1.4 + 0.15 * ((i * 37) % 7) / 6  # lows taller, a bit of jitter
        dur = 0.55 + ((i * 53) % 11) / 16
        delay = -((i * 29) % 13) / 10
        bars += f'<i style="--h:{min(rest, 1):.2f};--t:{dur:.2f}s;--dl:{delay:.2f}s"></i>'
    return f'<div class="eq" aria-hidden="true">{bars}</div>'


def home(t):
    feats = ""
    for i, f in enumerate(t["features"]):
        lis = "".join(f"<li>{icon('check')}{escape(x)}</li>" for x in f["items"])
        sub = f'<span class="h2-sub">{f["sub"]}</span>' if f.get("sub") else ""
        note = f'<p class="note">{f["note"]}</p>' if f.get("note") else ""
        quote = f'<p class="pledge">{f["quote"]}</p>' if f.get("quote") else ""
        feats += f"""<article class="feature f-{f['key']}{' flip' if i % 2 else ''}" id="f-{f['key']}">
  <div class="feature-text" data-reveal>
    <p class="label">{f['label']}</p>
    <h2>{f['h2']}{sub}</h2>
    <p>{f['p']}</p>
    <ul class="ticks">{lis}</ul>{quote}{note}{equalizer() if f['key'] == 'albums' else ''}
  </div>
  <div class="feature-media media-{f['key']}" data-scroll>{feature_media(t, f)}</div>
</article>
"""
    extras = "".join(f'<li>{icon(ic)}<div><b>{h}</b><span>{p}</span></div><small>{where}</small></li>' for ic, h, p, where in t["extras"])
    # Themes gallery: only skins with a real screenshot in assets/shots are shown.
    tabs, panes = "", ""
    shown = [s for s in SKINS if (ROOT / "assets/shots" / f"skin-{s}.webp").exists()]
    for i, s in enumerate(shown):
        name, desc = t["skins"][s]
        on = i == 0
        tabs += (f'<button type="button" role="tab" id="tab-{s}" aria-controls="skin-{s}" aria-selected="{"true" if on else "false"}" '
                 f'tabindex="{0 if on else -1}"><b>{name}</b><span>{desc}</span></button>')
        w, h = webp_size(ROOT / "assets/shots" / f"skin-{s}.webp")
        panes += (f'<figure class="skin{" on" if on else ""}" role="tabpanel" id="skin-{s}" aria-labelledby="tab-{s}"{"" if on else " hidden"}>'
                  f'<img src="/assets/shots/skin-{s}.webp" alt="{escape(t["skin_alt"].format(name=name))}" width="{w}" height="{h}" loading="lazy" decoding="async"></figure>')
    scenes = ""
    for i, (k, time, h, p, shot, shot_alt) in enumerate(t["scenes"]):
        kind = "inset-phone" if shot.startswith("iphone") else "inset-window"
        scenes += f"""<figure class="scene" data-reveal style="--d:{(i % 2)*0.08}s">
  <div class="scene-visual" data-scroll><div class="scene-photo"><img src="/assets/photos/{k}.jpg" alt="{escape(t['photo_alts'][k])}" loading="lazy" decoding="async" width="1600" height="1067"></div>
  <img class="scene-inset {kind}" src="/assets/shots/{shot}" alt="{escape(shot_alt)}" loading="lazy" decoding="async"></div>
  <figcaption><span class="time">{time}</span><h3>{h}</h3><p>{p}</p></figcaption>
</figure>"""
    priv = "".join(f"<li>{icon('check')}{x}</li>" for x in t["priv_list"])
    plats = ""
    for k, (name, req, primary, extra) in t["platforms"].items():
        if k == "ios":
            action = f'<a class="btn btn-primary" href="{APP_STORE[t["lang"]]}">{icon("apple")}{primary}</a>'
        else:
            ic = {"windows": "msstore", "linux": "snap"}.get(k, "download")
            action = f'<a class="btn btn-primary" href="{PRIMARY[k]}">{icon(ic)}{primary}</a>'
        if extra == "LINUX":
            links = "".join(f'<a href="{u}">{n}</a>' for n, u in LINUX_FILES)
        else:
            links = "".join(f'<a href="{LINKS[code]}">{n}</a>' for n, code in extra)
        note = f'<p class="small">{t["mac_note"]}</p>' if k == "mac" else ""
        new = f' <b class="tag-new">{t["ios_new"]}</b>' if k == "ios" else ""
        plats += f"""<li class="platform" data-os="{k}">
  <div class="platform-head">{icon(PLATFORM_ICON[k])}<div><h3>{name}{new}</h3><span>{req}</span></div><em class="detected">{t['dl_detected']}</em></div>
  {action}{f'<p class="alt-links">{links}</p>' if links else ''}{note}
</li>"""
    body = f"""<body class="home">
<canvas id="scene" aria-hidden="true"></canvas>
{header(t, 'home')}
<main id="contenu" tabindex="-1">
  <section class="hero">
    <div class="wrap hero-grid">
      <div class="hero-text">
        <a class="launch" href="{APP_STORE[t['lang']]}"><b>{t['launch'][0]}</b>{t['launch'][1]}{icon("arrow")}</a>
        <h1>{t['h1']}</h1>
        <p class="lead">{t['lead']}</p>
        <div class="cta">{download_button(t)}<a class="btn btn-ghost btn-large" href="#telecharger">{t['dl_all']}</a></div>
        <p class="cta-note">{t['dl_note']}</p>
      </div>
      {phone("iphone-radios.jpg", t["hero_alts"][2], "p-hero", lazy=False)}
    </div>
    {dial(t)}
    <div class="wrap hero-stage" data-scroll="stage">
      {window("windows-player.webp", t["hero_alts"][0], 1167, 739, "w-hero", lazy=False)}
      {window("mini-player.webp", t["hero_alts"][1], 420, 112, "w-mini-hero", lazy=False)}
    </div>
  </section>

  <section class="features" id="fonctions">
    <div class="wrap">
{feats}    </div>
  </section>

  <section class="extras">
    <div class="wrap">
      <h2 data-reveal>{t['extras_h2']}</h2>
      <ul class="extras-list" data-reveal>{extras}</ul>
    </div>
  </section>

  <section class="themes" id="themes">
    <div class="wrap">
      <div class="section-head" data-reveal>
        <p class="label">{t['themes_label']}</p>
        <h2>{t['themes_h2']}</h2>
        <p class="sub">{t['themes_sub']}</p>
      </div>
      <div class="gallery" data-gallery>
        <div class="gallery-tabs" role="tablist" aria-label="{t['themes_label']}">{tabs}</div>
        <div class="gallery-stage">{panes}</div>
      </div>
      <p class="gallery-note">{t['themes_note']}</p>
    </div>
  </section>

  <section class="day">
    <div class="wrap">
      <div class="section-head" data-reveal>
        <h2>{t['day_h2']}</h2>
      </div>
      <div class="scenes">{scenes}</div>
    </div>
  </section>

  <section class="privacy" id="vie-privee">
    <div class="wrap privacy-grid">
      <div data-reveal>
        {scrub(t['priv_h2'])}
        <p class="sub">{t['priv_p']}</p>
        <a class="link" href="{t['paths']['privacy']}">{t['priv_link']}</a>
      </div>
      <ul class="ticks big" data-reveal style="--d:.1s">{priv}</ul>
    </div>
  </section>

  <section class="download" id="telecharger">
    <div class="wrap">
      <div class="section-head" data-reveal>
        <h2>{t['dl_h2']}</h2>
        <p class="sub">{t['dl_sub']}</p>
      </div>
      <ul class="platforms" data-reveal>{plats}</ul>
      <p class="all-versions"><a class="link" href="{RELEASES}">{t['all_versions']}</a></p>
    </div>
  </section>

  <section class="support-block" id="soutenir">
    <div class="wrap">
      <figure class="kofi-card" data-reveal>
        <img src="/assets/photos/groupe.jpg" alt="{escape(t['kofi_alt'])}" loading="lazy" decoding="async" width="1600" height="1067">
        <figcaption>
          <h2>{t['kofi_h2']}</h2>
          <p>{t['kofi_p']}</p>
          <a class="btn btn-kofi" href="{KOFI}">{icon('coffee')}{t['kofi_btn']}</a>
          <small>{t['kofi_note']}</small>
        </figcaption>
      </figure>
      <div class="oss" data-reveal>
        <div><h3>{t['oss_h3']}</h3><p>{t['oss_p']}</p></div>
        <a class="btn btn-ghost" href="{GITHUB}">{icon('code')}{t['oss_btn']}</a>
      </div>
    </div>
  </section>

  <section class="final">
    <div class="wrap">
      <img src="/assets/img/icon-512.png" alt="" width="96" height="96" loading="lazy">
      <h2>{t['final_h2']}</h2>
      <p>{t['final_p']}</p>
      <div class="cta">{download_button(t)}<a class="btn btn-ghost btn-large" href="#telecharger">{t['dl_all']}</a></div>
    </div>
  </section>
</main>
"""
    return head(t, t["title"], t["desc"], "home") + "\n" + body + footer(t)


def webp_size(path):
    """Width and height of a WebP file (VP8, VP8L or VP8X), standard library only."""
    b = path.read_bytes()[:40]
    kind = b[12:16]
    if kind == b"VP8X":
        return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
    if kind == b"VP8L":
        bits = int.from_bytes(b[21:25], "little")
        return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    return int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF


# Privacy, support, legal, terms
# ---------------------------------------------------------------------------
PRIVACY = {
    "fr": lambda t: f"""<div class="kicker">Player</div>
<h1>Confidentialité</h1>
<p class="updated">Dernière mise à jour : {UPDATED['fr']}</p>
<p>Player est édité par <strong>{legal_name(t)}</strong>.</p>
<p class="tldr"><strong>En bref : Player ne collecte aucune donnée personnelle.</strong> Il n'y a ni compte, ni publicité, ni pistage, ni statistiques d'utilisation, ni rapport de plantage envoyé à l'éditeur. Player n'a aucun serveur.</p>
<h2 id="appareil">Ce qui reste sur ton appareil</h2>
<p>Tes radios, tes podcasts, tes dossiers de musique, tes réglages, ton journal d'écoute et ta progression sont enregistrés uniquement sur ton appareil. L'éditeur n'y a jamais accès.</p>
<p>Les identifiants que tu saisis pour Plex, Nextcloud, Subsonic (comme Navidrome) ou Bandcamp sont gardés dans le trousseau sécurisé de ton système et ne sont envoyés qu'au service concerné.</p>
<p>Sur iPhone, iPad et Mac, si tu actives la synchronisation, tes listes passent par <strong>ton propre</strong> iCloud Drive, géré par Apple.</p>
<h2 id="services">Les services que Player contacte</h2>
<p>Player se connecte directement, depuis ton appareil, aux services nécessaires. Comme pour tout site web, ils voient ton adresse IP et la demande faite :</p>
<ul>
<li>les radios et podcasts que tu écoutes (leurs propres serveurs) ;</li>
<li>Radio Browser (radio-browser.info), pour rechercher des radios ;</li>
<li>l'annuaire Apple Podcasts et Apple Music (itunes.apple.com), pour les podcasts et les pochettes ;</li>
<li>LRCLIB (lrclib.net), pour les paroles ;</li>
<li>MusicBrainz, Cover Art Archive et Deezer, pour les pochettes et les informations sur les morceaux ;</li>
<li>Radio France, pour les titres en cours sur ses radios ;</li>
<li>Plex, Nextcloud, Bandcamp ou ton serveur Subsonic, seulement si tu les ajoutes.</li>
</ul>
<p>Player ne leur envoie rien d'autre que la recherche ou le contenu demandé. Leur propre politique de confidentialité s'applique. Les boutons « Ouvrir dans Spotify » ou « Apple Music » ouvrent ces apps ou sites, qui ont leurs propres règles.</p>
<h2 id="autorisations">Autorisations</h2>
<p>Player ne demande une autorisation qu'au moment où une fonction en a besoin :</p>
<ul>
<li><strong>Réseau local</strong> : pour joindre ton serveur Plex ou Nextcloud à la maison ;</li>
<li><strong>Alarmes</strong> (iOS 26 et plus) : pour que le réveil sonne même quand Player est fermé ;</li>
<li><strong>Notifications</strong> : réveil, nouveaux épisodes, artistes suivis ;</li>
<li><strong>Photos</strong> : seulement l'image que tu choisis pour une pochette ou un logo ; Player ne voit pas le reste de ta photothèque.</li>
</ul>
<h2 id="conservation">Conservation et suppression</h2>
<p>Tes données restent sur ton appareil tant que tu les gardes. Tu peux les supprimer à tout moment dans l'app (radios, abonnements, téléchargements, déconnexion de Plex ou de Subsonic), ou toutes d'un coup en supprimant Player. Comme l'éditeur ne détient aucune donnée sur toi, il n'y a rien à lui demander de supprimer.</p>
<h2 id="enfants">Enfants</h2>
<p>Player ne collecte aucune donnée, y compris auprès des enfants.</p>
<h2 id="site">Ce site</h2>
<p>Ce site n'utilise ni cookie, ni outil de statistiques, ni police ou script chargé depuis un autre site. Il est hébergé par GitHub Pages, qui enregistre l'adresse IP des visiteurs pour la sécurité du service (voir les <a href="/mentions-legales/">mentions légales</a>).</p>
<h2 id="contact">Contact</h2>
<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>""",
    "en": lambda t: f"""<div class="kicker">Player</div>
<h1>Privacy</h1>
<p class="updated">Last updated: {UPDATED['en']}</p>
<p>Player is published by <strong>{legal_name(t)}</strong>.</p>
<p class="tldr"><strong>In short: Player collects no personal data.</strong> No account, no ads, no tracking, no usage statistics, no crash reports sent to the publisher. Player has no server.</p>
<h2 id="device">What stays on your device</h2>
<p>Your stations, podcasts, music folders, settings, listening history and progress are stored only on your device. The publisher never has access to them.</p>
<p>Credentials you enter for Plex, Nextcloud, Subsonic (such as Navidrome) or Bandcamp are kept in your system's secure keychain and sent only to that service.</p>
<p>On iPhone, iPad and Mac, if you turn on sync, your lists go through <strong>your own</strong> iCloud Drive, run by Apple.</p>
<h2 id="services">Services Player contacts</h2>
<p>Player connects directly from your device to the services it needs. Like any website, they see your IP address and the request:</p>
<ul>
<li>the stations and podcasts you listen to (their own servers);</li>
<li>Radio Browser (radio-browser.info), to search stations;</li>
<li>the Apple Podcasts and Apple Music directory (itunes.apple.com), for podcasts and artwork;</li>
<li>LRCLIB (lrclib.net), for lyrics;</li>
<li>MusicBrainz, Cover Art Archive and Deezer, for artwork and song details;</li>
<li>Radio France, for the current songs on its stations;</li>
<li>Plex, Nextcloud, Bandcamp or your Subsonic server, only if you add them.</li>
</ul>
<p>Player sends them nothing but the search or the content requested. Their own privacy policies apply. The "Open in Spotify" or "Apple Music" buttons open those apps or sites, which have their own rules.</p>
<h2 id="permissions">Permissions</h2>
<p>Player only asks for a permission when a feature needs it:</p>
<ul>
<li><strong>Local network</strong>: to reach your Plex or Nextcloud server at home;</li>
<li><strong>Alarms</strong> (iOS 26 and later): so the alarm rings even when Player is closed;</li>
<li><strong>Notifications</strong>: alarm, new episodes, followed artists;</li>
<li><strong>Photos</strong>: only the picture you pick for an artwork or a logo; Player can't see the rest of your library.</li>
</ul>
<h2 id="retention">Retention and deletion</h2>
<p>Your data stays on your device for as long as you keep it. You can delete it at any time in the app (stations, subscriptions, downloads, signing out of Plex or Subsonic), or all at once by deleting Player. Since the publisher holds no data about you, there is nothing to ask them to delete.</p>
<h2 id="children">Children</h2>
<p>Player collects no data, including from children.</p>
<h2 id="site">This website</h2>
<p>This website uses no cookies, no analytics, and no fonts or scripts loaded from other sites. It is hosted by GitHub Pages, which logs visitors' IP addresses to keep the service secure (see the <a href="/en/legal/">legal notice</a>).</p>
<h2 id="contact">Contact</h2>
<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>""",
}

SUPPORT = {
    "fr": lambda t: f"""<div class="kicker">Player</div>
<h1>Assistance</h1>
<p class="updated">Un problème, une question, une idée ? On te répond.</p>
<div class="contact-cards">
  <a href="mailto:{EMAIL}">{icon('mail')}<b>Écrire un e-mail</b><span>{EMAIL}</span></a>
  <a href="{GITHUB}/issues">{icon('bug')}<b>Signaler un bug</b><span>Sur GitHub</span></a>
  <a href="{DISCORD}">{icon('chat')}<b>En discuter</b><span>Sur Discord</span></a>
</div>
<h2 id="faq">Questions fréquentes</h2>
<details><summary>Faut-il un compte ?</summary><p>Non. Des radios et des podcasts sont déjà là au premier lancement.</p></details>
<details><summary>Une radio ne joue plus ?</summary><p>Les flux changent parfois d'adresse. Modifie-la ou cherche-la à nouveau dans l'annuaire.</p></details>
<details><summary>Comment marche le réveil ?</summary><p>Sur iOS 26 et plus, il sonne même app fermée ; touche « Écouter la radio » pour lancer ta station. Sur iOS 17 à 25, une notification sonne à l'heure prévue : touche-la.</p></details>
<details><summary>Où sont mes albums ?</summary><p>Ajoute un dossier (iCloud Drive, Fichiers, Nextcloud...) ou connecte Plex dans l'onglet Albums.</p></details>
<details><summary>Pourquoi pas d'enregistrement des radios sur l'App Store ?</summary><p>Les règles d'Apple ne le permettent pas pour l'instant.</p></details>
<details><summary>Player est-il vraiment gratuit ?</summary><p>Oui, sans publicité ni achat intégré. Si tu veux soutenir le projet, tu peux <a href="{KOFI}">offrir un café sur Ko-fi</a>.</p></details>
<h2 id="confidentialite">Confidentialité</h2>
<p>Player ne collecte aucune donnée. Tout est expliqué dans la <a href="/confidentialite/">politique de confidentialité</a>.</p>""",
    "en": lambda t: f"""<div class="kicker">Player</div>
<h1>Support</h1>
<p class="updated">A problem, a question, an idea? We'll get back to you.</p>
<div class="contact-cards">
  <a href="mailto:{EMAIL}">{icon('mail')}<b>Send an email</b><span>{EMAIL}</span></a>
  <a href="{GITHUB}/issues">{icon('bug')}<b>Report a bug</b><span>On GitHub</span></a>
  <a href="{DISCORD}">{icon('chat')}<b>Chat about it</b><span>On Discord</span></a>
</div>
<h2 id="faq">FAQ</h2>
<details><summary>Do I need an account?</summary><p>No. Stations and podcasts are already there on first launch.</p></details>
<details><summary>A station stopped playing?</summary><p>Stream addresses sometimes change. Edit it, or search for it again in the directory.</p></details>
<details><summary>How does the alarm work?</summary><p>On iOS 26 and later it rings even when the app is closed; tap "Listen to the radio" to start your station. On iOS 17 to 25, a notification rings at the set time: tap it.</p></details>
<details><summary>Where are my albums?</summary><p>Add a folder (iCloud Drive, Files, Nextcloud...) or connect Plex in the Albums tab.</p></details>
<details><summary>Why no radio recording on the App Store?</summary><p>Apple's rules don't allow it for now.</p></details>
<details><summary>Is Player really free?</summary><p>Yes, with no ads and no in-app purchases. If you'd like to support the project, you can <a href="{KOFI}">buy a coffee on Ko-fi</a>.</p></details>
<h2 id="privacy">Privacy</h2>
<p>Player collects no data. Everything is explained in the <a href="/en/privacy/">privacy policy</a>.</p>""",
}

LEGAL = {
    "fr": lambda t: f"""<div class="kicker">player.utopiaz.net</div>
<h1>Mentions légales</h1>
<p class="updated">Dernière mise à jour : {LEGAL_UPDATED['fr']}</p>
<h2>Éditeur</h2>
<p>Ce site et l'application Player sont édités par <strong>{legal_name(t)}</strong>, à titre individuel.<br>Contact : <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2>Directeur de la publication</h2>
<p>{legal_name(t)}</p>
<h2>Hébergement</h2>
<p>GitHub Pages, service de GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis. <a href="https://github.com">github.com</a></p>
<h2>Données personnelles et cookies</h2>
<p>Ce site ne dépose aucun cookie et n'utilise aucun outil de mesure d'audience. L'application Player ne collecte aucune donnée : voir la <a href="/confidentialite/">politique de confidentialité</a>.</p>
<h2>Propriété intellectuelle</h2>
<p>Le code de Player est un logiciel libre sous licence <a href="{GITHUB}/blob/main/LICENSE">GNU GPL v3</a>. Le nom, l'icône et les visuels de Player restent la propriété de leur auteur. Apple, iPhone, iPad, Mac, AirPlay, Siri et CarPlay sont des marques d'Apple Inc. Les autres marques citées appartiennent à leurs propriétaires.</p>
<h2 id="droits-auteur">Droits d'auteur et utilisation</h2>
<p>Player est un lecteur audio. Il ne diffuse, n'héberge et ne redistribue aucun contenu : les radios et les podcasts sont lus directement depuis les flux publics mis en ligne par leurs éditeurs, et les albums lus sont ceux que tu possèdes déjà, sur ton appareil ou sur tes propres serveurs.</p>
<p>Tu es seul responsable des fichiers que tu écoutes avec Player et de leur origine. L'éditeur de Player n'a aucun moyen de vérifier ces fichiers et ne peut être tenu responsable de la lecture de contenus obtenus de manière illicite, comme des albums piratés.</p>
<p>Les droits d'auteur et droits voisins liés aux programmes écoutés relèvent de leurs éditeurs : ce sont les stations de radio et les créateurs de podcasts qui gèrent les autorisations nécessaires à leur diffusion (pour la musique, notamment auprès de la SACEM). Les noms, logos et marques des stations et des podcasts appartiennent à leurs titulaires respectifs et sont affichés uniquement pour identifier les sources ; leur présence dans Player n'implique aucun partenariat officiel.</p>
<p>Player ne contourne aucune protection technique ni restriction géographique : si une source n'est pas disponible dans ton pays ou demande une autorisation, elle reste inaccessible.</p>
<p>La fonction d'enregistrement de la radio est destinée à un usage strictement personnel, dans le cadre de l'exception de copie privée prévue par le Code de la propriété intellectuelle (article L.122-5), à partir d'une source licite. Les enregistrements ne doivent être ni partagés, ni mis en ligne, ni diffusés publiquement.</p>
<p>Player ne collecte aucune donnée personnelle : pas de compte, pas de publicité, pas de pistage. Tes écoutes restent sur ton appareil.</p>
<h2 id="voiture">Utilisation en voiture</h2>
<p><strong>Utiliser un écran en conduisant peut provoquer un accident grave.</strong> Choisis ton écoute à l'arrêt, avant de prendre la route. Ne cherche jamais une radio, un podcast ou un album en conduisant, et ne manipule pas ton téléphone au volant.</p>
<p>Le conducteur est seul responsable de sa conduite et de l'usage qu'il fait de Player au volant. Les règles complètes sont dans les <a href="/conditions-utilisation/#voiture">conditions d'utilisation</a>.</p>
<h2>Crédits</h2>
<p>Animation 3D réalisée avec <a href="https://threejs.org">three.js</a> (licence MIT), hébergé sur ce site. Police : <a href="https://github.com/marcologous/Open-Sauce-Fonts">Open Sauce Two</a> (SIL Open Font License), hébergée sur ce site.</p>
<p>Photos de la section « Du matin au soir » : créées par IA avec Higgsfield. Photo du pique-nique : Vitaly Gariev, sur <a href="https://unsplash.com">Unsplash</a> (licence Unsplash). Logos des services de musique : <a href="https://simpleicons.org">Simple Icons</a> (CC0) ; ces noms et logos appartiennent à leurs propriétaires.</p>""",
    "en": lambda t: f"""<div class="kicker">player.utopiaz.net</div>
<h1>Legal notice</h1>
<p class="updated">Last updated: {LEGAL_UPDATED['en']}</p>
<h2>Publisher</h2>
<p>This website and the Player app are published by <strong>{legal_name(t)}</strong>, as an individual.<br>Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2>Hosting</h2>
<p>GitHub Pages, a service of GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA. <a href="https://github.com">github.com</a></p>
<h2>Personal data and cookies</h2>
<p>This website sets no cookies and uses no analytics. The Player app collects no data: see the <a href="/en/privacy/">privacy policy</a>.</p>
<h2>Intellectual property</h2>
<p>Player's code is free software under the <a href="{GITHUB}/blob/main/LICENSE">GNU GPL v3</a>. The Player name, icon and visuals remain the property of their author. Apple, iPhone, iPad, Mac, AirPlay, Siri and CarPlay are trademarks of Apple Inc. Other trademarks belong to their owners.</p>
<h2 id="copyright">Copyright and use</h2>
<p>Player is an audio player. It does not broadcast, host or redistribute any content: radio stations and podcasts are played directly from the public streams and feeds published by their owners, and the albums you play are the ones you already own, on your device or on your own servers.</p>
<p>You alone are responsible for the files you play with Player and where they come from. Player's publisher has no way to check these files and cannot be held responsible for playing content obtained unlawfully, such as pirated albums.</p>
<p>Copyright and related rights in the programmes you listen to belong to their publishers: radio stations and podcast creators handle the permissions needed to broadcast them (for music, with collecting societies such as SACEM in France). Station and podcast names, logos and trademarks belong to their respective owners and are shown only to identify the sources; their presence in Player does not imply any official partnership.</p>
<p>Player does not bypass any technical protection or geographic restriction: if a source is not available in your country or requires permission, it stays unavailable.</p>
<p>The radio recording feature is for strictly personal use, under the private copying exception of the French Intellectual Property Code (article L.122-5), from a lawful source. Recordings must not be shared, uploaded or broadcast publicly.</p>
<p>Player collects no personal data: no account, no ads, no tracking. Your listening stays on your device.</p>
<h2 id="driving">Use in a car</h2>
<p><strong>Using a screen while driving can cause a serious accident.</strong> Choose what to listen to while parked, before you set off. Never search for a station, a podcast or an album while driving, and do not handle your phone at the wheel.</p>
<p>The driver alone is responsible for their driving and for how they use Player at the wheel. The full rules are in the <a href="/en/terms/#driving">terms of use</a>.</p>
<h2>Credits</h2>
<p>3D animation made with <a href="https://threejs.org">three.js</a> (MIT license), hosted on this site. Typeface: <a href="https://github.com/marcologous/Open-Sauce-Fonts">Open Sauce Two</a> (SIL Open Font License), hosted on this site.</p>
<p>Photos in the “From morning to night” section: AI-generated with Higgsfield. Picnic photo: Vitaly Gariev, on <a href="https://unsplash.com">Unsplash</a> (Unsplash license). Music service logos: <a href="https://simpleicons.org">Simple Icons</a> (CC0); these names and logos belong to their owners.</p>""",
}

# The driving rules use the same words as the safety warning in the iPhone app: change both together.
# No clause may exclude liability that the law does not allow to exclude: French law would strike it out.
TERMS = {
    "fr": lambda t: f"""<div class="kicker">Player</div>
<h1>Conditions d'utilisation</h1>
<p class="updated">Dernière mise à jour : {LEGAL_UPDATED['fr']}</p>
<p class="tldr"><strong>La route avant tout.</strong> Utiliser un écran en conduisant peut provoquer un accident grave. Choisis ton écoute à l'arrêt, avant de partir.</p>
<h2>Objet</h2>
<p>Ces conditions s'appliquent à l'application Player, éditée par {legal_name(t)}, sur tous les appareils. En utilisant Player, tu t'engages à les respecter. Si tu ne les acceptes pas, n'utilise pas Player.</p>
<h2 id="voiture">Sécurité au volant</h2>
<p>Ces règles s'appliquent dès que tu écoutes Player dans un véhicule, que le son passe par le téléphone, le Bluetooth, un câble ou un système embarqué comme CarPlay, lorsque Player y est disponible.</p>
<p><strong>Si tu conduis :</strong></p>
<ul>
<li><strong>Choisis ton écoute à l'arrêt</strong>, avant de prendre la route.</li>
<li><strong>Ne cherche jamais</strong> une radio, un podcast ou un album en conduisant, et ne saisis aucun texte.</li>
<li><strong>Ne manipule pas ton téléphone</strong> ni ta tablette au volant, même à un feu rouge ou dans un embouteillage.</li>
<li><strong>Ne regarde pas l'écran</strong> pour suivre une pochette, des paroles ou une liste.</li>
<li>En roulant, limite-toi aux commandes au volant ou à la voix, et seulement si la circulation le permet. Même la voix peut te distraire.</li>
<li>Pour tout autre réglage, <strong>arrête-toi dans un endroit sûr et autorisé</strong>, ou demande à un passager.</li>
<li>Garde un volume qui te laisse entendre les klaxons et les sirènes. En France, les écouteurs et les casques audio sont interdits au volant.</li>
<li><strong>Respecte le code de la route</strong> en toutes circonstances, ainsi que les règles du pays où tu circules.</li>
</ul>
<p>En France, le conducteur doit rester à tout moment en état de manœuvrer sans délai (article R.412-6 du Code de la route). Il ne doit pas tenir un téléphone en main (article R.412-6-1), ni placer dans son champ de vision un écran allumé qui n'est pas une aide à la conduite ou à la navigation (article R.412-6-2). Tenir un téléphone ou placer un tel écran devant soi expose à une amende et à un retrait de points.</p>
<p>Player est un lecteur audio. Ce n'est ni une aide à la conduite, ni un équipement de sécurité. Qu'une fonction soit accessible en voiture ne veut pas dire qu'il est prudent de l'utiliser à cet instant.</p>
<h2 id="responsabilite">Responsabilité du conducteur</h2>
<p><strong>Le conducteur est seul responsable de sa conduite et de l'usage qu'il fait de Player au volant.</strong> C'est à lui de juger si la situation permet d'utiliser l'application, et de ne pas l'utiliser en cas de doute.</p>
<p>Dans les limites permises par la loi, l'éditeur de Player n'est pas responsable des accidents, dommages, amendes ou retraits de points qui résultent d'une conduite inattentive, du non-respect du code de la route ou d'un usage contraire à ces conditions.</p>
<h2>Contenus écoutés</h2>
<p>Tu es responsable des fichiers et des sources que tu ajoutes à Player. Les règles sur les droits d'auteur et l'enregistrement sont dans les <a href="/mentions-legales/#droits-auteur">mentions légales</a>.</p>
<h2>Disponibilité et garantie</h2>
<p>Player est gratuit et fourni en l'état, sans garantie, dans les limites permises par la loi. Une radio, un podcast ou un service peut s'arrêter ou changer sans que l'éditeur de Player y puisse quelque chose.</p>
<h2>Licence</h2>
<p>Le code de Player est un logiciel libre sous licence <a href="{GITHUB}/blob/main/LICENSE">GNU GPL v3</a>. Ces conditions ne retirent aucun des droits que cette licence te donne sur le code. Si tu as installé Player depuis une boutique d'applications, les conditions de cette boutique s'appliquent aussi.</p>
<h2>Tes droits</h2>
<p>Rien dans ces conditions n'écarte une responsabilité ou un droit que la loi interdit d'écarter, notamment en cas de dommage corporel causé par une faute de l'éditeur, ni les droits que la loi donne aux consommateurs.</p>
<p>Ces conditions sont soumises au droit français. Si tu habites dans un autre pays, tu gardes la protection des lois impératives de ce pays.</p>
<h2>Modifications et contact</h2>
<p>Ces conditions peuvent évoluer avec Player. La date en haut de la page indique la dernière version. Une question ? <a href="mailto:{EMAIL}">{EMAIL}</a></p>""",
    "en": lambda t: f"""<div class="kicker">Player</div>
<h1>Terms of use</h1>
<p class="updated">Last updated: {LEGAL_UPDATED['en']}</p>
<p class="tldr"><strong>The road comes first.</strong> Using a screen while driving can cause a serious accident. Choose what to listen to while parked, before you leave.</p>
<h2>Purpose</h2>
<p>These terms apply to the Player app, published by {legal_name(t)}, on every device. By using Player, you agree to follow them. If you do not accept them, do not use Player.</p>
<h2 id="driving">Safety at the wheel</h2>
<p>These rules apply whenever you listen to Player in a vehicle, whether the sound goes through the phone, Bluetooth, a cable or a built-in system such as CarPlay, where Player is available on it.</p>
<p><strong>If you are driving:</strong></p>
<ul>
<li><strong>Choose what to listen to while parked</strong>, before you set off.</li>
<li><strong>Never search</strong> for a station, a podcast or an album while driving, and never type any text.</li>
<li><strong>Do not handle your phone</strong> or tablet at the wheel, even at a red light or in a traffic jam.</li>
<li><strong>Do not look at the screen</strong> to follow cover art, lyrics or a list.</li>
<li>While moving, use only the steering wheel controls or your voice, and only if traffic allows it. Even voice control can distract you.</li>
<li>For anything else, <strong>stop in a safe and legal place</strong>, or ask a passenger.</li>
<li>Keep the volume low enough to hear horns and sirens. In France, earphones and headphones are forbidden at the wheel.</li>
<li><strong>Obey traffic laws</strong> at all times, including those of the country you are driving in.</li>
</ul>
<p>In France, drivers must be able to manoeuvre without delay at all times (article R.412-6 of the French Highway Code). They must not hold a phone (article R.412-6-1), or place in their field of view a working screen that is not a driving or navigation aid (article R.412-6-2). Holding a phone or placing such a screen in view can lead to a fine and licence points being removed.</p>
<p>Player is an audio player. It is neither a driving aid nor safety equipment. The fact that a feature is available in the car does not mean it is safe to use it at that moment.</p>
<h2 id="responsibility">The driver's responsibility</h2>
<p><strong>The driver alone is responsible for their driving and for how they use Player at the wheel.</strong> It is up to the driver to judge whether the situation allows using the app, and not to use it when in doubt.</p>
<p>To the extent permitted by law, Player's publisher is not liable for accidents, damage, fines or lost licence points that result from inattentive driving, from breaking traffic laws or from use contrary to these terms.</p>
<h2>What you listen to</h2>
<p>You are responsible for the files and sources you add to Player. The rules on copyright and recording are in the <a href="/en/legal/#copyright">legal notice</a>.</p>
<h2>Availability and warranty</h2>
<p>Player is free and provided as is, without warranty, to the extent permitted by law. A station, a podcast or a service may stop or change, and Player's publisher has no control over that.</p>
<h2>License</h2>
<p>Player's code is free software under the <a href="{GITHUB}/blob/main/LICENSE">GNU GPL v3</a>. These terms take away none of the rights that license gives you over the code. If you installed Player from an app store, that store's terms also apply.</p>
<h2>Your rights</h2>
<p>Nothing in these terms excludes a liability or a right that the law does not allow to be excluded, in particular for bodily injury caused by the publisher's fault, or the rights that the law gives consumers.</p>
<p>These terms are governed by French law. If you live in another country, you keep the protection of that country's mandatory laws.</p>
<h2>Changes and contact</h2>
<p>These terms may change as Player evolves. The date at the top of the page shows the latest version. A question? <a href="mailto:{EMAIL}">{EMAIL}</a></p>""",
}

PAGE_TITLES = {
    "privacy": {"fr": ("Confidentialité · Player", "Player ne collecte aucune donnée personnelle : ni compte, ni publicité, ni pistage."),
                "en": ("Privacy · Player", "Player collects no personal data: no account, no ads, no tracking.")},
    "support": {"fr": ("Assistance · Player", "Une question sur Player ? Écris-nous, signale un bug ou consulte les questions fréquentes."),
                "en": ("Support · Player", "A question about Player? Write to us, report a bug or read the FAQ.")},
    "legal": {"fr": ("Mentions légales · Player", "Éditeur, hébergement, droits d'auteur et crédits de Player et du site player.utopiaz.net."),
              "en": ("Legal notice · Player", "Publisher, hosting, copyright and credits for Player and player.utopiaz.net.")},
    "terms": {"fr": ("Conditions d'utilisation · Player", "Règles d'utilisation de Player, sécurité au volant et responsabilité du conducteur."),
              "en": ("Terms of use · Player", "Rules for using Player, safety at the wheel and the driver's responsibility.")},
}


def text_page(t, key, content):
    title, desc = PAGE_TITLES[key][t["lang"]]
    body = f"""<body class="page">
<div class="backdrop" aria-hidden="true"></div>
{header(t, key)}
<main id="contenu" tabindex="-1"><article class="doc">
{content(t)}
</article></main>
"""
    return head(t, title, desc, key) + "\n" + body + footer(t)


def not_found():
    t = T["fr"]
    content = lambda _t: """<div class="kicker">404</div>
<h1>Cette page s'est perdue entre deux stations.</h1>
<p class="updated" lang="en">This page got lost between two stations.</p>
<p><a class="btn btn-primary" href="/">Retour à l'accueil</a> <a class="btn btn-ghost" href="/en/" lang="en">Home (English)</a></p>"""
    PAGE_TITLES["404"] = {"fr": ("Page introuvable · Player", "Cette page n'existe pas.")}
    return text_page(t, "404", content)


def french_spacing(html):
    """French typography: no line break before : ; ? ! » or after «."""
    import re
    html = re.sub(r" ([:;?!»])", "\u00a0\\1", html)
    return html.replace("« ", "«\u00a0")


def write(rel, html):
    if 'lang="fr"' in html[:200]:
        html = french_spacing(html)
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")
    print("wrote", rel)


def main():
    for lang, t in T.items():
        p = t["paths"]
        write(p["home"].lstrip("/") + "index.html", home(t))
        write(p["privacy"].lstrip("/") + "index.html", text_page(t, "privacy", PRIVACY[lang]))
        write(p["support"].lstrip("/") + "index.html", text_page(t, "support", SUPPORT[lang]))
        write(p["legal"].lstrip("/") + "index.html", text_page(t, "legal", LEGAL[lang]))
        write(p["terms"].lstrip("/") + "index.html", text_page(t, "terms", TERMS[lang]))
    write("404.html", not_found())
    keys = ("home", "privacy", "support", "legal", "terms")
    urls = ""
    for key in keys:
        for lang, t in T.items():
            links = "".join(f'<xhtml:link rel="alternate" hreflang="{o["lang"]}" href="{SITE}{o["paths"][key]}"/>' for o in T.values())
            urls += f"<url><loc>{SITE}{t['paths'][key]}</loc>{links}</url>\n"
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + "</urlset>\n")
    if not LEGAL_NAME:
        print("\nWARNING: LEGAL_NAME is empty. Fill it in tools/build.py before going live.")


if __name__ == "__main__":
    main()
