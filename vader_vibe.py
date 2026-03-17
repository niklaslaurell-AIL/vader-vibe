import random

def visa_vader_vibe():
    vader_alternativ = [
        {"vader": "Soligt", "emoji": "☀️", "vibe": "Perfekt för en glass och solglasögon!"},
        {"vader": "Molnigt", "emoji": "☁️", "vibe": "En bra dag för en promenad eller en fika."},
        {"vader": "Regnigt", "emoji": "🌧️", "vibe": "Mysigt! Dags att tända ljus och lyssna på smattret."},
        {"vader": "Snöigt", "emoji": "❄️", "vibe": "Fram med pulkan och varm choklad!"},
        {"vader": "Åska", "emoji": "🌩️", "vibe": "Spännande! Bäst att stanna inne under en filt."},
        {"vader": "Blåsigt", "emoji": "🌬️", "vibe": "Håll i hatten! Perfekt väder för att flyga drake."}
    ]

    val = random.choice(vader_alternativ)
    temperatur = random.randint(-20, 30)

    print("=" * 40)
    print(f"       🌈 VÄDER-VIBE 🌈")
    print("-" * 40)
    print(f"Väder:      {val['vader']} {val['emoji']}")
    print(f"Temperatur: {temperatur}°C")
    print(f"Vibe:       {val['vibe']}")
    print("=" * 40)

if __name__ == "__main__":
    visa_vader_vibe()