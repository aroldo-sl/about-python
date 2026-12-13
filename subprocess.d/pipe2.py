#!/usr/bin/env python
"""
Beispiel (einfach) subprocess PIPE.
"""
import  sys, subprocess, shlex
from pathlib import Path
from itertools import zip_longest
this_file = Path(sys.argv[0])
print(f"BEGIN of {this_file}")

env = dict(GARBAGE="garbage",
                # RUBBISH="rubbish",
                )
cmd_default = "./pipe-to-Python.sh"


def stream(cmd = cmd_default):
    args = shlex.split(cmd)
    proc =  subprocess.Popen(args,
                       text=True,
                       stdout = subprocess.PIPE,
                       stderr = subprocess.PIPE,
                       env = env,
                             )
    all_output = zip_longest(proc.stdout, proc.stderr)

    for out, err in all_output:
        if out is not None:
            out = out.strip()
            print (f"W: {out}")
        if err is not None:
            err = err.strip()
            print(f"E: {err}")
stream(cmd = cmd_default)
print(f"END of {this_file}")
    






