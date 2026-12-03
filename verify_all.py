"""Run the accepted exact verifications from any working directory."""
from pathlib import Path
import subprocess
import sys

if sys.flags.optimize:
    raise SystemExit("Run without -O: verification assertions must remain enabled.")
root = Path(__file__).resolve().parent
checks = ["verify_randomized_profiles.py", "verify_profile_improvement.py",
          "lower_check.py", "verify_randomized_lower.py",
          "verify_upper_bounds_independently.py"]
for name in checks:
    print("Checking " + name, flush=True)
    subprocess.run([sys.executable, str(root / "python" / name)], cwd=root, check=True)
print("All exact verifications passed.", flush=True)
