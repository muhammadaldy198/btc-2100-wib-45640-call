import os

ENTRY = "BTC at 21:00 WIB: $45,640. After the $42,965 flush and a 13.7% day, short-covering into thin Saturday liquidity lifts it toward the $46,029 intraday high, but trapped longs cap it below $46,300. Wrong below $43,800: that reopens $42,000."


# One number, one case: the rebound stalls under trapped supply.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
