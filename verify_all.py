"""Run exact checks for the current paper and lower-bound supplement."""
from pathlib import Path
import argparse
import subprocess
import sys

if sys.flags.optimize:
    raise SystemExit("Run without -O: verification assertions must remain enabled.")

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--historical", action="store_true",
                    help="also verify the earlier upper-bound constructions")
args = parser.parse_args()
root = Path(__file__).resolve().parent
checks = [["verify_main_profiles.py"], ["lower_check.py"], ["verify_randomized_lower.py"]]
if args.historical:
    checks += [["verify_randomized_profiles.py"], ["verify_profile_improvement.py"]]
checks += [["verify_upper_bounds_independently.py"] + (["--historical"] if args.historical else [])]
for name, *options in checks:
    print("Checking " + name, flush=True)
    subprocess.run([sys.executable, str(root/"python"/name), *options], cwd=root, check=True)
print("All exact verifications passed.", flush=True)
