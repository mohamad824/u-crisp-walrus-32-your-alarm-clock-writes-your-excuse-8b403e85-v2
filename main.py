import os

ENTRY = "HR: I rang at 6:47; by the third snooze, you negotiated a hostage exchange with the blanket. I demand overtime pay and resign effective 6:48."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
    print(len(ENTRY))
