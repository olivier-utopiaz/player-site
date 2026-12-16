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
LEGAL_NAME = ""            # Seller name exactly as shown on the App Store
UPDATED = {"fr": "16 décembre 2026", "en": "December 16, 2026"}
EMAIL = "developer@utopiaz.net"
GITHUB = "https://github.com/olivier-utopiaz/player"
DISCORD = "https://discord.gg/ZUdKePDbz9"
KOFI = "https://ko-fi.com/utopiazlelab"
APP_STORE = ""             # App Store link once the app is live; empty = "coming soon"
MS_STORE = "https://apps.microsoft.com/detail/9MWGK5K09JQR"
SNAP_STORE = "https://snapcraft.io/utopiaz-player"
MAC_DOWNLOAD = GITHUB + "/releases/latest"
OTHER_DOWNLOAD = GITHUB + "/releases/tag/android-windows-beta"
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
T = {
    "fr": {
        "lang": "fr", "other": "en", "other_label": "EN", "other_name": "English",
        "paths": {"home": "/", "privacy": "/confidentialite/", "support": "/assistance/", "legal": "/mentions-legales/", "404": "/404.html"},
        "nav": {"features": "Fonctions", "privacy": "Vie privée", "support": "Assistance", "download": "Télécharger"},
        "skip": "Aller au contenu", "nav_label": "Navigation principale",
        "menu": "Menu",
        "title": "Player : tes radios, tes podcasts et tes albums dans une seule app",
        "desc": "Player réunit plus de 50 000 radios, tes podcasts et ta musique dans une app gratuite, sans compte, sans publicité et sans pistage. iPhone, iPad, Mac, Windows, Linux et Android.",
        "eyebrow": "Radio · Podcasts · Albums",
        "h1": "Toute ta musique.<br><span class=\"grad\">Une seule app.</span>",
        "lead": "Tes radios, tes podcasts et tes albums, réunis dans une app native, rapide et respectueuse.",
        "appstore": "Bientôt sur l'App Store", "appstore_live": "Télécharger dans l'App Store", "soon": "Bientôt",
        "others": "Toutes les plateformes", "local_folder": "Dossier local", "sources_label": "Sources de musique prises en charge", "on": "Disponible sur", "on_soon": "Bientôt sur", "top": "Revenir en haut", "lang_label": "Langue",
        "kofi_kicker": "Soutenir Player", "kofi_h2": "Gratuit pour tous,<br>grâce à toi.", "kofi_p": "Player n'a ni publicité, ni abonnement, ni données à revendre. Il vit grâce à celles et ceux qui l'aiment. Un café de temps en temps aide à payer les comptes développeur Apple et Microsoft, et à garder du temps pour les prochaines nouveautés.", "kofi_btn": "Offrir un café sur Ko-fi", "kofi_note": "Sans compte, en quelques secondes. Merci ❤️", "kofi_alt": "Un groupe d'amis écoute de la musique autour d'une guitare lors d'un pique-nique",
        "pills": ["Gratuit", "Sans compte", "Sans publicité", "Sans pistage", "Logiciel libre"],
        "statement": "Plus de 50 000 radios du monde entier, tes podcasts préférés et toute ta musique. Au même endroit, dans ta poche comme sur ton bureau.",
        "figures": [("50 000+", "radios dans le monde"), ("6", "plateformes"), ("0", "donnée collectée"), ("0 €", "pour toujours")],
        "show_kicker": "Une app, quatre façons d'écouter",
        "steps": [
            ("radios", "01", "Les radios du monde entier.", "Cherche par nom, ville ou style. Le titre en cours s'affiche avec sa pochette, et un geste suffit pour le retrouver dans Spotify ou Apple Music.",
             ["Plus de 50 000 stations", "Favoris en vignettes, liste ou grille", "Une sélection prête dès le premier lancement"]),
            ("podcasts", "02", "Tes podcasts, là où tu t'étais arrêté.", "Abonne-toi depuis l'annuaire Apple Podcasts ou un fichier OPML. Player retient ta position, même d'un appareil à l'autre.",
             ["Chapitres et vitesse de 0,75× à 2×", "Silences raccourcis, voix renforcée", "Téléchargement pour l'écoute hors ligne"]),
            ("albums", "03", "Ta musique, où qu'elle soit.<span class=\"h3-sub\">Sur ton poste, sur ton cloud…</span>", "Un dossier sur ton appareil, iCloud Drive, OneDrive, Google Drive, Nextcloud, Plex, Navidrome ou Bandcamp : Player réunit ta bibliothèque et la joue sans blanc entre les morceaux.",
             ["Qualité affichée : FLAC, bits, kHz", "Pochettes et crédits retrouvés tout seuls", "Albums écoutables hors ligne"]),
            ("ecoutes", "04", "Tes écoutes, rien qu'à toi.", "Ton temps d'écoute de l'année, et chaque titre entendu à la radio, avec l'heure et la station. Un geste suffit pour le retrouver dans Spotify ou Apple Music.",
             ["Ton année en musique", "Le journal des titres entendus", "Gardé sur ton appareil, jamais envoyé"]),
        ],
        "phone_alts": {"radios": "Player sur iPhone : les radios favorites et les radios classées par catégorie", "podcasts": "Player sur iPhone : les podcasts à reprendre et les abonnements",
                       "albums": "Player sur iPhone : les albums classés par style", "ecoutes": "Player sur iPhone : l'écran Mes écoutes avec le temps d'écoute de l'année"},
        "desk_kicker": "Sur ton bureau",
        "desk_h2": "Aussi beau sur grand écran.",
        "desk_sub": "Sur Mac, Windows et Linux, Player prend toute la place qu'il faut : barre latérale, mini lecteur toujours au premier plan, raccourcis clavier.",
        "desk_tabs": ["Radios", "Mes écoutes", "Réveil"],
        "desk_alts": ["Player sur Mac : les radios classées par catégorie, avec la barre de lecture", "Player sous Linux : l'écran Mes écoutes", "Player sur Mac : le réglage du réveil en musique"],
        "life_kicker": "Dans ta journée",
        "life_h2": "Player t'accompagne,<br>du réveil à la nuit.",
        "scenes": [
            ("matin", "7 h 00", "Réveil en douceur, avec ta radio", "Le réveil sonne avec ta station préférée, même quand l'app est fermée.", "Réveil · 7:00", "Ondes Jazz démarre en douceur"),
            ("bureau", "10 h 30", "La musique au bureau", "Le mini lecteur reste dans un coin de l'écran pendant que tu travailles.", "En direct", "Littoral FM · Pop"),
            ("trajet", "18 h 15", "Tes podcasts en route", "L'épisode reprend là où tu l'avais laissé, même sans réseau.", "Reprise à 24:12", "Les coulisses du son"),
            ("soir", "23 h 00", "Bonne nuit en musique", "Le minuteur baisse le son doucement, puis tout s'arrête.", "Minuteur · 30 min", "Fondu en fin de minuteur"),
        ],
        "photo_alts": {"matin": "Une personne se réveille et regarde Player sur son iPhone", "bureau": "Une personne travaille sur son ordinateur avec Player ouvert",
                       "trajet": "Une personne écoute un podcast avec des écouteurs dans les transports", "soir": "Une personne s'endort avec de la musique"},
        "themes_kicker": "Thèmes",
        "themes_h2": "Choisis ton ambiance.",
        "themes_sub": "Sobre et élégant au quotidien, Néon pour les soirées, Cassette pour la nostalgie. Et la couleur d'accent que tu préfères.",
        "themes_alts": ["Le grand lecteur en thème Néon", "Le grand lecteur en thème Cassette"],
        "more_kicker": "Et tout le reste",
        "more_h2": "Pensé dans les moindres détails.",
        "cards": [
            ("alarm", "Réveil en musique", "Il sonne même quand Player est fermé (iOS 26 et plus), avec ta radio, les jours que tu choisis et un volume progressif.", True),
            ("heart", "Mes écoutes", "Ton temps d'écoute et le journal des titres entendus, gardés sur ton appareil.", True),
            ("timer", "Minuteur", "Endors-toi en musique, le son baisse en douceur.", False),
            ("widget", "Widgets", "Sur l'écran d'accueil et l'écran verrouillé.", False),
            ("siri", "Siri et Raccourcis", "« Dis Siri, écoute Ondes Jazz dans Player. »", False),
            ("airplay", "AirPlay", "Envoie le son vers tes enceintes et ta télé.", False),
            ("lyrics", "Paroles synchronisées", "Suis les paroles ligne par ligne.", False),
            ("eq", "Égaliseur", "Règle le son à ton goût, préréglages compris.", False),
        ],
        "priv_kicker": "Vie privée",
        "priv_h2": "Ce que tu écoutes ne regarde que toi.",
        "zero_label": "donnée collectée",
        "priv_list": ["Pas de compte à créer", "Pas de publicité, pas de pistage, pas de statistiques", "Pas de serveur : tout reste sur ton appareil",
                      "Tes identifiants restent dans le trousseau de ton système", "Synchro par ton propre iCloud, si tu le veux"],
        "priv_link": "Lire la politique de confidentialité",
        "plat_kicker": "Partout",
        "plat_h2": "Sur tous tes appareils.",
        "plat_sub": "Une seule app, la même expérience, du téléphone au PC.",
        "platforms": [("phone", "iPhone", "App Store, bientôt"), ("tablet", "iPad", "App Store, bientôt"), ("laptop", "Mac", "Téléchargement direct"),
                      ("windows", "Windows", "Microsoft Store"), ("linux", "Linux", "Snap Store, .deb, .rpm"), ("android", "Android", "Fichier APK")],
        "oss_h3": "Libre et ouvert.",
        "oss_p": "Player est un logiciel libre sous licence GNU GPL v3. Tout son code est public : tu peux le lire, le vérifier, l'améliorer.",
        "oss_btn": "Voir le code sur GitHub",
        "final_h2": "Prêt à écouter ?",
        "final_p": "Gratuit, sans compte, sans publicité. Pour toujours.",
        "footer_tag": "Tes radios, tes podcasts et tes albums dans une seule app.",
        "f_app": "Player", "f_help": "Aide", "f_more": "Utopiaz",
        "f_links": {"features": "Fonctions", "download": "Télécharger", "source": "Code source", "support": "Assistance", "privacy": "Confidentialité",
                    "legal": "Mentions légales", "discord": "Discord", "kofi": "Soutenir Player", "blog": "utopiaz.net"},
        "f_copy": "© 2026 Utopiaz. Logiciel libre sous licence GNU GPL v3.",
        "f_apple": "Apple, iPhone, iPad, Mac, AirPlay et Siri sont des marques d'Apple Inc.",
        "placeholder": "[nom légal à compléter]",
    },
    "en": {
        "lang": "en", "other": "fr", "other_label": "FR", "other_name": "Français",
        "paths": {"home": "/en/", "privacy": "/en/privacy/", "support": "/en/support/", "legal": "/en/legal/", "404": "/404.html"},
        "nav": {"features": "Features", "privacy": "Privacy", "support": "Support", "download": "Download"},
        "skip": "Skip to content", "nav_label": "Main navigation",
        "menu": "Menu",
        "title": "Player: your radio stations, podcasts and albums in one app",
        "desc": "Player brings more than 50,000 radio stations, your podcasts and your music together in one free app, with no account, no ads and no tracking. iPhone, iPad, Mac, Windows, Linux and Android.",
        "eyebrow": "Radio · Podcasts · Albums",
        "h1": "All your music.<br><span class=\"grad\">One app.</span>",
        "lead": "Your radio stations, podcasts and albums, together in one native, fast and respectful app.",
        "appstore": "Coming soon to the App Store", "appstore_live": "Download on the App Store", "soon": "Soon",
        "others": "All platforms", "local_folder": "Local folder", "sources_label": "Supported music sources", "on": "Get it on", "on_soon": "Coming soon to", "top": "Back to top", "lang_label": "Language",
        "kofi_kicker": "Support Player", "kofi_h2": "Free for everyone,<br>thanks to you.", "kofi_p": "Player has no ads, no subscription and no data to sell. It lives thanks to the people who love it. A coffee now and then helps pay for the Apple and Microsoft developer accounts, and keeps time free for what comes next.", "kofi_btn": "Buy a coffee on Ko-fi", "kofi_note": "No account needed, takes seconds. Thank you ❤️", "kofi_alt": "A group of friends listens to music around a guitar at a picnic",
        "pills": ["Free", "No account", "No ads", "No tracking", "Open source"],
        "statement": "More than 50,000 stations from around the world, your favorite podcasts and all your music. In one place, in your pocket and on your desk.",
        "figures": [("50,000+", "stations worldwide"), ("6", "platforms"), ("0", "data collected"), ("$0", "forever")],
        "show_kicker": "One app, four ways to listen",
        "steps": [
            ("radios", "01", "Radio from all over the world.", "Search by name, city or style. The current song shows up with its artwork, and one tap finds it in Spotify or Apple Music.",
             ["More than 50,000 stations", "Favorites as tiles, list or grid", "A selection ready on first launch"]),
            ("podcasts", "02", "Your podcasts, right where you left off.", "Subscribe from the Apple Podcasts directory or an OPML file. Player remembers your position, even across devices.",
             ["Chapters and speed from 0.75× to 2×", "Shortened silences, voice boost", "Downloads for offline listening"]),
            ("albums", "03", "Your music, wherever it lives.<span class=\"h3-sub\">On your computer, in your cloud…</span>", "A folder on your device, iCloud Drive, OneDrive, Google Drive, Nextcloud, Plex, Navidrome or Bandcamp: Player gathers your library and plays it gapless.",
             ["Quality shown: FLAC, bits, kHz", "Artwork and credits found for you", "Albums available offline"]),
            ("ecoutes", "04", "Your listening, yours alone.", "Your listening time for the year, and every song heard on the radio, with the time and the station. One tap finds it in Spotify or Apple Music.",
             ["Your year in music", "A log of the songs you heard", "Kept on your device, never sent"]),
        ],
        "phone_alts": {"radios": "Player on iPhone: favorite stations and stations sorted by category", "podcasts": "Player on iPhone: podcasts to resume and subscriptions",
                       "albums": "Player on iPhone: albums sorted by style", "ecoutes": "Player on iPhone: the My Listening screen with the year's listening time"},
        "desk_kicker": "On your desk",
        "desk_h2": "Just as beautiful on a big screen.",
        "desk_sub": "On Mac, Windows and Linux, Player uses all the room it needs: a sidebar, a mini player that stays on top, keyboard shortcuts.",
        "desk_tabs": ["Radio", "My Listening", "Alarm"],
        "desk_alts": ["Player on Mac: stations sorted by category, with the playback bar", "Player on Linux: the My Listening screen", "Player on Mac: setting the music alarm"],
        "life_kicker": "Through your day",
        "life_h2": "Player is with you,<br>from morning to night.",
        "scenes": [
            ("matin", "7:00 AM", "Wake up to your station", "The alarm plays your favorite station, even when the app is closed.", "Alarm · 7:00", "Jazz Waves fades in"),
            ("bureau", "10:30 AM", "Focused at work", "The mini player sits in a corner of your screen while you work.", "Live", "Coastline FM · Pop"),
            ("trajet", "6:15 PM", "Podcasts on the go", "Your episode picks up where you left it, even offline.", "Resume at 24:12", "Behind the Sound"),
            ("soir", "11:00 PM", "Fall asleep to music", "The sleep timer gently lowers the volume, then everything stops.", "Sleep timer · 30 min", "Fades out at the end"),
        ],
        "photo_alts": {"matin": "A person wakes up and looks at Player on their iPhone", "bureau": "A person works on their computer with Player open",
                       "trajet": "A person listens to a podcast with earbuds while commuting", "soir": "A person falls asleep to music"},
        "themes_kicker": "Themes",
        "themes_h2": "Set the mood.",
        "themes_sub": "Clean and elegant every day, Neon for late nights, Cassette for nostalgia. And the accent color you like best.",
        "themes_alts": ["The large player with the Neon theme", "The large player with the Cassette theme"],
        "more_kicker": "And everything else",
        "more_h2": "Thought through, down to the details.",
        "cards": [
            ("alarm", "Music alarm", "It rings even when Player is closed (iOS 26 and later), with your station, on the days you pick, with a gentle volume ramp.", True),
            ("heart", "My Listening", "Your listening time and a log of the songs you heard, kept on your device.", True),
            ("timer", "Sleep timer", "Drift off to music as the sound fades out.", False),
            ("widget", "Widgets", "On the Home Screen and the Lock Screen.", False),
            ("siri", "Siri and Shortcuts", "\"Hey Siri, play Jazz Waves in Player.\"", False),
            ("airplay", "AirPlay", "Send the sound to your speakers and TV.", False),
            ("lyrics", "Synced lyrics", "Follow the words line by line.", False),
            ("eq", "Equalizer", "Tune the sound your way, presets included.", False),
        ],
        "priv_kicker": "Privacy",
        "priv_h2": "What you listen to is nobody's business.",
        "zero_label": "data collected",
        "priv_list": ["No account to create", "No ads, no tracking, no analytics", "No server: everything stays on your device",
                      "Your credentials stay in your system's keychain", "Sync through your own iCloud, if you want"],
        "priv_link": "Read the privacy policy",
        "plat_kicker": "Everywhere",
        "plat_h2": "On all your devices.",
        "plat_sub": "One app, the same experience, from phone to PC.",
        "platforms": [("phone", "iPhone", "App Store, soon"), ("tablet", "iPad", "App Store, soon"), ("laptop", "Mac", "Direct download"),
                      ("windows", "Windows", "Microsoft Store"), ("linux", "Linux", "Snap Store, .deb, .rpm"), ("android", "Android", "APK file")],
        "oss_h3": "Free and open.",
        "oss_p": "Player is free software under the GNU GPL v3. All of its code is public: you can read it, check it, improve it.",
        "oss_btn": "See the code on GitHub",
        "final_h2": "Ready to listen?",
        "final_p": "Free, no account, no ads. Forever.",
        "footer_tag": "Your radio stations, podcasts and albums in one app.",
        "f_app": "Player", "f_help": "Help", "f_more": "Utopiaz",
        "f_links": {"features": "Features", "download": "Download", "source": "Source code", "support": "Support", "privacy": "Privacy",
                    "legal": "Legal notice", "discord": "Discord", "kofi": "Support Player", "blog": "utopiaz.net"},
        "f_copy": "© 2026 Utopiaz. Free software under the GNU GPL v3.",
        "f_apple": "Apple, iPhone, iPad, Mac, AirPlay and Siri are trademarks of Apple Inc.",
        "placeholder": "[legal name to fill in]",
    },
}


def legal_name(t):
    return escape(LEGAL_NAME) if LEGAL_NAME else f'<span class="placeholder">{t["placeholder"]}</span>'


# ---------------------------------------------------------------------------
# Shared layout
# ---------------------------------------------------------------------------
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
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{SITE}{t['paths'][key]}">
<meta property="og:image" content="{SITE}/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/img/favicon-32.png">
<link rel="icon" type="image/png" sizes="64x64" href="/assets/img/favicon-64.png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/css/site.css">
<script src="/assets/js/site.js" defer></script>
</head>"""


def store_buttons(t):
    def b(href, ic, small, big, extra=""):
        tag = f'<a class="btn btn-primary btn-store" href="{href}"{extra}>' if href else '<span class="btn btn-primary btn-store is-soon">'
        end = "</a>" if href else "</span>"
        return f'{tag}{icon(ic)}<span><small>{small}</small>{big}</span>{end}'
    return (b(MS_STORE, "msstore", t["on"], "Microsoft Store")
            + b(SNAP_STORE, "snap", t["on"], "Snap Store")
            + b(APP_STORE, "apple", t["on"] if APP_STORE else t["on_soon"], "App Store"))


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
    n = t["nav"]
    p = t["paths"]
    home = p["home"]
    cur = lambda k: ' aria-current="page"' if k == key else ""
    return f"""<a class="skip" href="#contenu">{t['skip']}</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{home}"><img src="/assets/img/favicon-64.png" alt="" width="30" height="30">Player</a>
    <button class="menu-toggle" aria-expanded="false" aria-controls="nav" aria-label="{t['menu']}"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="{t['nav_label']}">
      <a href="{home}#fonctions">{n['features']}</a>
      <a href="{p['privacy']}"{cur('privacy')}>{n['privacy']}</a>
      <a href="{p['support']}"{cur('support')}>{n['support']}</a>
      {lang_switch(t, key)}
      <a class="btn btn-primary btn-small" href="{home}#plateformes">{n['download']}</a>
    </nav>
  </div>
</header>"""


def footer(t):
    p, f = t["paths"], t["f_links"]
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-brand">
      <a class="brand" href="{p['home']}"><img src="/assets/img/favicon-64.png" alt="" width="30" height="30">Player</a>
      <p>{t['footer_tag']}</p>
    </div>
    <div>
      <h4>{t['f_app']}</h4>
      <ul>
        <li><a href="{p['home']}#fonctions">{f['features']}</a></li>
        <li><a href="{p['home']}#plateformes">{f['download']}</a></li>
        <li><a href="{GITHUB}">{f['source']}</a></li>
      </ul>
    </div>
    <div>
      <h4>{t['f_help']}</h4>
      <ul>
        <li><a href="{p['support']}">{f['support']}</a></li>
        <li><a href="{p['privacy']}">{f['privacy']}</a></li>
        <li><a href="{p['legal']}">{f['legal']}</a></li>
      </ul>
    </div>
    <div>
      <h4>{t['f_more']}</h4>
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
def phone_html(t):
    alts = t["phone_alts"]
    screens = "".join(
        f'<div class="app app-{k}"><img src="/assets/shots/iphone-{k}.jpg" alt="{escape(alts[k])}" width="642" height="1334" loading="lazy"></div>'
        for k in ("radios", "podcasts", "albums", "ecoutes"))
    return f"""<div class="phone" data-phone data-screen="radios">
  <div class="screen">
    <div class="island"></div>
    <div class="status" aria-hidden="true"><span data-clock>9:41</span><i>●●● ▮</i></div>
    {screens}
  </div>
</div>"""


def home(t):
    lang = t["lang"]
    steps = ""
    for key, num, h3, p, items in t["steps"]:
        lis = "".join(f"<li>{escape(i)}</li>" for i in items)
        extra = sources_row(t) if key == "albums" else ""
        steps += f'<article class="step" data-step="{key}"><div class="num">{num}</div><h3>{h3}</h3><p>{p}</p><ul>{lis}</ul>{extra}</article>\n'
    figures = "".join(f'<div class="figure" data-reveal style="--d:{i*0.1}s"><b class="{"r" if i == 2 else ""}">{a}</b><span>{b}</span></div>' for i, (a, b) in enumerate(t["figures"]))
    cards = ""
    for i, (ic, h, p, wide) in enumerate(t["cards"]):
        cards += f'<div class="card{" wide" if wide else ""}" data-reveal style="--d:{(i%4)*0.08}s"><div class="ico">{icon(ic)}</div><h3>{h}</h3><p>{p}</p></div>'
    priv = "".join(f"<li>{x}</li>" for x in t["priv_list"])
    plats = ""
    for i, (ic, name, sub) in enumerate(t["platforms"]):
        href = {"Mac": MAC_DOWNLOAD, "Windows": MS_STORE, "Linux": SNAP_STORE, "Android": OTHER_DOWNLOAD}.get(name, APP_STORE or "#plateformes")
        plats += f'<a class="platform" href="{href}" data-reveal style="--d:{i*0.06}s">{icon(ic)}<b>{name}</b><span>{sub}</span></a>'
    pills = "".join(f"<li>{p}</li>" for p in t["pills"])
    shots = ["mac-radios.jpg", "linux-mes-ecoutes.jpg", "mac-reveil.jpg"]
    desk_imgs = "".join(f'<img src="/assets/shots/{s}" alt="{escape(a)}" loading="lazy" width="1400" height="900" class="{"on" if i == 0 else ""}" data-shot="{i}">' for i, (s, a) in enumerate(zip(shots, t["desk_alts"])))
    desk_tabs = "".join(f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-tab="{i}">{x}</button>' for i, x in enumerate(t["desk_tabs"]))
    scenes = ""
    for i, (k, time, h, p, chip_a, chip_b) in enumerate(t["scenes"]):
        scenes += f"""<figure class="scene scene-{k}" data-reveal style="--d:{(i%2)*0.1}s">
  <img src="/assets/photos/{k}.jpg" alt="{escape(t['photo_alts'][k])}" loading="lazy" onerror="this.remove()">
  <div class="scene-glass"><span class="dot"></span><div><b>{chip_a}</b><span>{chip_b}</span></div></div>
  <figcaption><span class="time">{time}</span><h3>{h}</h3><p>{p}</p></figcaption>
</figure>"""
    th = t["themes_alts"]
    body = f"""<body class="home">
<canvas id="scene" aria-hidden="true"></canvas>
<div class="backdrop" aria-hidden="true"></div>
{header(t, 'home')}
<main id="contenu">
  <section class="hero">
    <div class="wrap">
      <img class="hero-icon" src="/assets/img/icon-512.png" alt="" width="96" height="96">
      <div class="eyebrow">{t['eyebrow']}</div>
      <h1>{t['h1']}</h1>
      <p class="lead">{t['lead']}</p>
      <div class="cta">{store_buttons(t)}</div>
      <a class="more-link" href="#plateformes">{t['others']} →</a>
      <ul class="pills">{pills}</ul>
    </div>
    <span class="scroll-hint" aria-hidden="true"></span>
  </section>

  <section class="statement">
    <div class="wrap">
      <p data-words>{t['statement']}</p>
      <div class="figures">{figures}</div>
    </div>
  </section>

  <section class="section" id="fonctions">
    <div class="wrap">
      <div class="kicker" data-reveal>{t['show_kicker']}</div>
      <div class="showcase">
        <div class="steps">
{steps}        </div>
        <div class="phone-col">{phone_html(t)}</div>
      </div>
    </div>
  </section>

  <section class="section desk">
    <div class="wrap center">
      <div class="kicker" data-reveal>{t['desk_kicker']}</div>
      <h2 data-reveal>{t['desk_h2']}</h2>
      <p class="sub" data-reveal>{t['desk_sub']}</p>
      <div class="tabs" role="tablist" data-reveal>{desk_tabs}</div>
      <div class="laptop" data-reveal data-tilt>
        <div class="laptop-screen">{desk_imgs}</div>
        <div class="laptop-base"></div>
      </div>
    </div>
  </section>

  <section class="section life">
    <div class="wrap">
      <div class="kicker" data-reveal>{t['life_kicker']}</div>
      <h2 data-reveal>{t['life_h2']}</h2>
      <div class="scenes">{scenes}</div>
    </div>
  </section>

  <section class="section themes">
    <div class="wrap themes-grid">
      <div>
        <div class="kicker" data-reveal>{t['themes_kicker']}</div>
        <h2 data-reveal>{t['themes_h2']}</h2>
        <p class="sub" data-reveal>{t['themes_sub']}</p>
        <div class="accents" data-reveal aria-hidden="true"><i style="--c:#f0435e"></i><i style="--c:#35d0e6"></i><i style="--c:#4c8dff"></i><i style="--c:#34c77b"></i><i style="--c:#ffb340"></i><i style="--c:#a78bfa"></i></div>
      </div>
      <div class="theme-shots">
        <img src="/assets/shots/theme-neon.jpg" alt="{th[0]}" loading="lazy" width="900" height="1043" data-reveal>
        <img src="/assets/shots/theme-cassette.jpg" alt="{th[1]}" loading="lazy" width="900" height="1001" data-reveal style="--d:.15s">
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="kicker" data-reveal>{t['more_kicker']}</div>
      <h2 data-reveal>{t['more_h2']}</h2>
      <div class="grid">{cards}</div>
    </div>
  </section>

  <section class="section" id="vie-privee">
    <div class="wrap privacy-block">
      <div data-reveal><div class="zero">0</div><div class="zero-label">{t['zero_label']}</div></div>
      <div>
        <div class="kicker" data-reveal>{t['priv_kicker']}</div>
        <h2 data-reveal>{t['priv_h2']}</h2>
        <ul class="checks" data-reveal>{priv}</ul>
        <a class="link-arrow" href="{t['paths']['privacy']}">{t['priv_link']} →</a>
      </div>
    </div>
  </section>

  <section class="section" id="plateformes">
    <div class="wrap center">
      <div class="kicker" data-reveal>{t['plat_kicker']}</div>
      <h2 data-reveal>{t['plat_h2']}</h2>
      <p class="sub" data-reveal>{t['plat_sub']}</p>
      <div class="platforms">{plats}</div>
      <div class="oss" data-reveal style="text-align:left">
        <div><h3>{t['oss_h3']}</h3><p>{t['oss_p']}</p></div>
        <a class="btn btn-ghost" href="{GITHUB}">{icon('code')}{t['oss_btn']}</a>
      </div>
    </div>
  </section>

  <section class="section kofi" id="soutenir">
    <div class="wrap">
      <figure class="kofi-card" data-reveal>
        <img src="/assets/photos/groupe.jpg" alt="{escape(t['kofi_alt'])}" loading="lazy" onerror="this.remove()">
        <figcaption>
          <div class="kicker">{t['kofi_kicker']}</div>
          <h2>{t['kofi_h2']}</h2>
          <p>{t['kofi_p']}</p>
          <a class="btn btn-kofi" href="{KOFI}">{icon('coffee')}{t['kofi_btn']}</a>
          <small>{t['kofi_note']}</small>
        </figcaption>
      </figure>
    </div>
  </section>

  <section class="final">
    <div class="wrap">
      <img src="/assets/img/icon-512.png" alt="" width="120" height="120" data-reveal>
      <h2 data-reveal>{t['final_h2']}</h2>
      <p data-reveal>{t['final_p']}</p>
      <div class="cta" data-reveal>{store_buttons(t)}</div>
      <a class="more-link" href="#plateformes" data-reveal>{t['others']} →</a>
    </div>
  </section>
</main>
<script type="module" src="/assets/js/scene.min.js"></script>
"""
    return head(t, t["title"], t["desc"], "home") + "\n" + body + footer(t)


# ---------------------------------------------------------------------------
# Privacy, support, legal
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
<details><summary>Où sont mes albums ?</summary><p>Ajoute un dossier (iCloud Drive, Fichiers, Nextcloud…) ou connecte Plex dans l'onglet Albums.</p></details>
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
<details><summary>Where are my albums?</summary><p>Add a folder (iCloud Drive, Files, Nextcloud…) or connect Plex in the Albums tab.</p></details>
<details><summary>Why no radio recording on the App Store?</summary><p>Apple's rules don't allow it for now.</p></details>
<details><summary>Is Player really free?</summary><p>Yes, with no ads and no in-app purchases. If you'd like to support the project, you can <a href="{KOFI}">buy a coffee on Ko-fi</a>.</p></details>
<h2 id="privacy">Privacy</h2>
<p>Player collects no data. Everything is explained in the <a href="/en/privacy/">privacy policy</a>.</p>""",
}

LEGAL = {
    "fr": lambda t: f"""<div class="kicker">player.utopiaz.net</div>
<h1>Mentions légales</h1>
<p class="updated">Dernière mise à jour : {UPDATED['fr']}</p>
<h2>Éditeur</h2>
<p>Ce site et l'application Player sont édités par <strong>{legal_name(t)}</strong>, à titre individuel.<br>Contact : <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2>Directeur de la publication</h2>
<p>{legal_name(t)}</p>
<h2>Hébergement</h2>
<p>GitHub Pages, service de GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis. <a href="https://github.com">github.com</a></p>
<h2>Données personnelles et cookies</h2>
<p>Ce site ne dépose aucun cookie et n'utilise aucun outil de mesure d'audience. L'application Player ne collecte aucune donnée : voir la <a href="/confidentialite/">politique de confidentialité</a>.</p>
<h2>Propriété intellectuelle</h2>
<p>Le code de Player est un logiciel libre sous licence <a href="{GITHUB}/blob/main/LICENSE">GNU GPL v3</a>. Le nom, l'icône et les visuels de Player restent la propriété de leur auteur. Apple, iPhone, iPad, Mac, AirPlay et Siri sont des marques d'Apple Inc. Les autres marques citées appartiennent à leurs propriétaires.</p>
<h2>Crédits</h2>
<p>Animation 3D réalisée avec <a href="https://threejs.org">three.js</a> (licence MIT), hébergé sur ce site.</p>
<p>Photos : Rifki Kurniawan, Vitaly Gariev, Harry Feller et Bermix Studio, sur <a href="https://unsplash.com">Unsplash</a> (licence Unsplash). Logos des services de musique : <a href="https://simpleicons.org">Simple Icons</a> (CC0) ; ces noms et logos appartiennent à leurs propriétaires.</p>""",
    "en": lambda t: f"""<div class="kicker">player.utopiaz.net</div>
<h1>Legal notice</h1>
<p class="updated">Last updated: {UPDATED['en']}</p>
<h2>Publisher</h2>
<p>This website and the Player app are published by <strong>{legal_name(t)}</strong>, as an individual.<br>Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2>Hosting</h2>
<p>GitHub Pages, a service of GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA. <a href="https://github.com">github.com</a></p>
<h2>Personal data and cookies</h2>
<p>This website sets no cookies and uses no analytics. The Player app collects no data: see the <a href="/en/privacy/">privacy policy</a>.</p>
<h2>Intellectual property</h2>
<p>Player's code is free software under the <a href="{GITHUB}/blob/main/LICENSE">GNU GPL v3</a>. The Player name, icon and visuals remain the property of their author. Apple, iPhone, iPad, Mac, AirPlay and Siri are trademarks of Apple Inc. Other trademarks belong to their owners.</p>
<h2>Credits</h2>
<p>3D animation made with <a href="https://threejs.org">three.js</a> (MIT license), hosted on this site.</p>
<p>Photos: Rifki Kurniawan, Vitaly Gariev, Harry Feller and Bermix Studio, on <a href="https://unsplash.com">Unsplash</a> (Unsplash license). Music service logos: <a href="https://simpleicons.org">Simple Icons</a> (CC0); these names and logos belong to their owners.</p>""",
}

PAGE_TITLES = {
    "privacy": {"fr": ("Confidentialité · Player", "Player ne collecte aucune donnée personnelle : ni compte, ni publicité, ni pistage."),
                "en": ("Privacy · Player", "Player collects no personal data: no account, no ads, no tracking.")},
    "support": {"fr": ("Assistance · Player", "Une question sur Player ? Écris-nous, signale un bug ou consulte les questions fréquentes."),
                "en": ("Support · Player", "A question about Player? Write to us, report a bug or read the FAQ.")},
    "legal": {"fr": ("Mentions légales · Player", "Éditeur, hébergement et crédits du site player.utopiaz.net."),
              "en": ("Legal notice · Player", "Publisher, hosting and credits for player.utopiaz.net.")},
}


def text_page(t, key, content):
    title, desc = PAGE_TITLES[key][t["lang"]]
    body = f"""<body class="page">
<div class="backdrop" aria-hidden="true"></div>
{header(t, key)}
<main id="contenu"><article class="doc">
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
    write("404.html", not_found())
    if not LEGAL_NAME:
        print("\nWARNING: LEGAL_NAME is empty. Fill it in tools/build.py before going live.")


if __name__ == "__main__":
    main()
