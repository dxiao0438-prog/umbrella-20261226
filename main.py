import os

TEXT = "That was not breaking, that was me resigning: a hundred drizzles without thanks, then one sideways gust before your meeting, so I chose the satellite-dish life."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
