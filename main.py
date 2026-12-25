from pathlib import Path
from shutil import copyfile

try:
    output = Path("/output/entry.png")
    output.parent.mkdir(exist_ok=True)
    copyfile(Path(__file__).with_name("entry.jpg"), output)
except OSError as error:
    print(f"Copy skipped: {error}")

print("Entry ready.")
