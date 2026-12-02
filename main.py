from pathlib import Path
import sys

ENTRY = "Virgo, this week you'll understand the legacy code. Tell no one; that's how it chooses a new host."

if not 1 <= len(ENTRY) <= 159 or not ENTRY.strip() or '\n' in ENTRY or '\r' in ENTRY:
    raise ValueError('The horoscope must be one nonblank line of 1–159 characters')

output_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('/output')
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / 'entry.txt').write_bytes(ENTRY.encode('utf-8'))
