#!/usr/bin/env python3
"""Diff two JSON semantic trees by node id. Dependency-free.
Usage: tree_diff.py before.json after.json
Output: added/removed/changed ids as JSON."""
import json, sys
def load(p):
    d=json.load(open(p)); nodes=d.get("nodes",d) if isinstance(d,dict) else d
    return {n["id"]:n for n in nodes}
def main():
    a,b=load(sys.argv[1]),load(sys.argv[2])
    out={"added":sorted(b.keys()-a.keys()),"removed":sorted(a.keys()-b.keys()),
         "changed":sorted(k for k in a.keys()&b.keys() if a[k]!=b[k])}
    print(json.dumps(out))
if __name__=="__main__": main()
