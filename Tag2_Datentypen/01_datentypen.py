# Termin 2, Lektion 1: Datentypen
# Zuerst vorhersagen (ohne Computer), dann ausführen.

title = "eden"
year = 2008
duration_seconds = 596.5
is_hdr = False
subtitle_language = None

print(title, year)
print(type(year), type(duration_seconds), type(is_hdr), type(subtitle_language))
print(duration_seconds / 60)
print(int(duration_seconds) // 60, "min", int(duration_seconds) % 60, "s")
print(f"{title} ({year})")
print(title.upper(), len(title))
print(not is_hdr)
print(subtitle_language is None)

print(year + 1)
print(str(year) + "1")

height = "1080"  # So kommt eine Zahl aus input() oder aus einer Datei: als Text
print(height * 2)
print(int(height) * 2)
print(height > 720)
