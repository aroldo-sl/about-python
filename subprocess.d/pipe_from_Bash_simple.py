#!/usr/bin/env python
"""
Beispiel (einfach) subprocess PIPE.
"""
import  sys, subprocess, shlex
from pathlib import Path
this_file = Path(sys.argv[0])
print(f"BEGIN of {this_file}")

env = dict(GARBAGE="garbage",
                # RUBBISH="rubbish",
                )
cmd = "./pipe-to-Python.sh"
args = shlex.split(cmd)
for word in subprocess.Popen(args,
                       text=True,
                       stdout = subprocess.PIPE,
                       env = env,
                             ).stdout:
    print(word.strip())
print(f"END of {this_file}")
    






