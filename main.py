# Quick fix, three days later: one tiny typo, one total rewrite.
import os

TEXT = "Quick fix: one typo, 10 minutes! Day 3: I proudly replaced the app with a rewrite — your drafts read-only, your photo a grey silhouette, the cron job holding up the building deleted. Enjoy the minimalism!"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(TEXT)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
