import os

TEXT = "Most 'urgent' emails are only urgent because someone waited until Friday to send them, then marked them urgent to make the delay your emergency."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
