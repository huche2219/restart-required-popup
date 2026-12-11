import os

LINE = "Restart required to install updates. Your 40 unsaved tabs, three hours of work, and the flow state you waited all week for will be gone the moment you click Restart Now."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
