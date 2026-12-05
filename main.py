"""Write the prepared editorial news image to the make.fun output path."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent
OUTPUT = Path('/output')
OUTPUT.mkdir(parents=True, exist_ok=True)
shutil.copyfile(ROOT / 'entry.png', OUTPUT / 'entry.png')
