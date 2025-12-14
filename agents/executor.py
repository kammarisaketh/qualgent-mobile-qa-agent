import subprocess

# Hardcoded coordinates for demo (YouTube icon on Pixel 6 home screen)
APP_COORDS = {
    "youtube": (911,1569),  # center-ish bottom row
}

def execute(action: str):
    action = action.lower()

    if "youtube" in action:
        x, y = APP_COORDS["youtube"]
        subprocess.run(["adb", "shell", "input", "tap", str(x), str(y)])
        print("Executed: Tap YouTube")
    else:
        print("Action not recognized:", action)

if __name__ == "__main__":
    execute("Tap YouTube icon")
