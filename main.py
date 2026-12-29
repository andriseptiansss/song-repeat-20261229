import os

LINE = (
    "Dreams by Fleetwood Mac, looped in cheap earbuds on my morning walks "
    "through one whole rainy season, always waiting for the bass under "
    "'thunder only happens when it's raining'."
)

def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
