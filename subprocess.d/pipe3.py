#!/usr/bin/env python
"""
Beispiel (einfach) subprocess PIPE.
"""
from  subprocess import Popen, PIPE
from shlex import split
from itertools import zip_longest

def stream(cmd = "ls"):
    args = split(cmd)
    proc =  Popen(args,
                       text=True,
                       stdout = PIPE,
                       stderr = PIPE,
                       env = None,
                             )
    messages = zip_longest(proc.stdout, proc.stderr, fillvalue = "")
    for out, err in messages:
        out = out.strip()
        err = err.strip()
        yield (out, err)
    






