import random

# Zufällige Zahl zwischen 1 und 100
geheime_zahl = random.randint(1, 100)

versuche = 0
print("Ich habe mir eine Zahl zwischen 1 und 100 ausgedacht.")
print("Kannst du sie erraten?")

while True:
    tipp = input("Gib deinen Tipp ein: ")

    # Prüfen, ob die Eingabe eine Zahl ist
    if not tipp.isdigit():
        print("Bitte gib eine gültige Zahl ein!")
        continue

    tipp = int(tipp)
    versuche += 1

    if tipp < geheime_zahl:
        print("Zu klein!")
    elif tipp > geheime_zahl:
        print("Zu groß!")
    else:
        print(f"🎉 Richtig! Die Zahl war {geheime_zahl}.")
        print(f"Du hast {versuche} Versuche gebraucht.")
        break
