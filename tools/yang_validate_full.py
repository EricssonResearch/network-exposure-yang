#!/usr/bin/env python3
"""Validate the full XML corpus with yanglint against a *flat* YANG module directory.

Usage: yang_validate_full.py --moddir data/yang-modules-patched --corpus data/xml-corpus-full
         [--classes "Assets,Exposure,..."] [--errors-out artifacts/yang/errors.tsv] [--jobs 8] [--quiet]
Per class (= first-level sub-directory of --corpus; Exposure/<sub> is reported as Exposure/<sub> too)
prints OK/FAIL counts and the first yanglint error per failing file. Exit code 0 iff every file is OK.
The module set loaded into yanglint is every *.yang in --moddir (all of them are top-level or imported
modules; yanglint tolerates loading imported modules explicitly). Files under a directory named
`excluded` or `documentations` are skipped.
"""
import argparse, concurrent.futures as cf, os, re, subprocess, sys, collections

def find_modules(moddir):
    mods = sorted(f for f in os.listdir(moddir) if f.endswith(".yang"))
    # keep only the newest revision of each module name
    newest = {}
    for f in mods:
        name = f.split("@")[0].replace(".yang", "")
        rev = f.split("@")[1].replace(".yang", "") if "@" in f else ""
        if name not in newest or rev > newest[name][0]:
            newest[name] = (rev, f)
    return [os.path.join(moddir, f) for _, f in sorted(newest.values(), key=lambda t: t[1])]

NS_RE = re.compile(r'xmlns(?::[A-Za-z0-9_-]+)?="([^"]+)"')
CORE_NS = ("urn:ietf:params:xml:ns:yang:ietf-network", "urn:ietf:params:xml:ns:yang:ietf-network-topology")

def module_namespaces(mods):
    """module path -> namespace string (parsed from the .yang text)."""
    out = {}
    for m in mods:
        txt = open(m, errors="ignore").read()
        mm = re.search(r'namespace\s+"([^"]+)"', txt)
        if mm: out[m] = mm.group(1)
    return out

def select_modules(xml, mods, ns_of, all_modules):
    """Load only the modules whose namespace the instance declares (+ RFC 8345 base); imports are
    resolved by yanglint through -p. Loading every module in the directory is optional (--all-modules):
    with libyang 2.1.30 the unused fast-/gigabit-ethernet-port modules trigger a 'When condition cyclic
    dependency' schema error that has nothing to do with the instance."""
    if all_modules: return mods
    declared = set(NS_RE.findall(open(xml, errors="ignore").read(2_000_000))) | set(CORE_NS)
    return [m for m in mods if ns_of.get(m) in declared]

def validate(args):
    xml, moddir, mods, ns_of, all_modules = args
    cmd = ["yanglint", "-t", "data", "-p", moddir] + select_modules(xml, mods, ns_of, all_modules) + [xml]
    p = subprocess.run(cmd, capture_output=True, text=True)
    out = (p.stdout + p.stderr)
    errs = [l for l in out.splitlines() if re.search(r"err|YANGLINT\[E\]", l)]
    ok = p.returncode == 0 and not errs
    return xml, ok, (errs[0] if errs else (out.strip().splitlines()[0] if (not ok and out.strip()) else ""))

def classify(path, corpus):
    rel = os.path.relpath(path, corpus).split(os.sep)
    if rel[0] == "Exposure" and len(rel) > 2:
        return "Exposure/" + rel[1]
    return rel[0]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--moddir", required=True); ap.add_argument("--corpus", required=True)
    ap.add_argument("--classes", default=""); ap.add_argument("--errors-out"); ap.add_argument("--jobs", type=int, default=os.cpu_count() or 4)
    ap.add_argument("--quiet", action="store_true", help="only print the per-class summary")
    ap.add_argument("--all-modules", action="store_true", help="load every module of --moddir for every file")
    a = ap.parse_args()
    mods = find_modules(a.moddir); ns_of = module_namespaces(mods)
    files = []
    for root, dirs, fs in os.walk(a.corpus):
        dirs[:] = [d for d in dirs if d not in ("excluded", "documentations", "yang", "hw-models")]
        for f in fs:
            if f.endswith(".xml"):
                files.append(os.path.join(root, f))
    files.sort()
    if a.classes:
        want = set(a.classes.split(","))
        files = [f for f in files if classify(f, a.corpus).split("/")[0] in want]
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        results = list(ex.map(validate, [(f, a.moddir, mods, ns_of, a.all_modules) for f in files]))
    per = collections.OrderedDict(); kinds = collections.Counter(); failing = []
    for xml, ok, err in results:
        c = classify(xml, a.corpus); per.setdefault(c, [0, 0])
        per[c][0 if ok else 1] += 1
        if not ok:
            failing.append((xml, err)); kinds[re.sub(r"\s*\(Data location.*|\s*\(Schema location.*", "", re.sub(r"^.*?(err\s*:|YANGLINT\[E\]:?)\s*", "", err))[:160]] += 1
            if not a.quiet: print(f"FAIL {os.path.relpath(xml, a.corpus)} :: {err}")
    tot_ok = sum(v[0] for v in per.values()); tot = len(results)
    print(f"\nModules ({len(mods)}): " + ", ".join(os.path.basename(m) for m in mods))
    print(f"{'class':<22} {'OK':>5} {'FAIL':>5} {'total':>6}")
    for c, (ok, fail) in per.items(): print(f"{c:<22} {ok:>5} {fail:>5} {ok+fail:>6}")
    print(f"{'ALL':<22} {tot_ok:>5} {tot-tot_ok:>5} {tot:>6}")
    if kinds:
        print("\nFailure kinds (first error per file):")
        for k, n in kinds.most_common(): print(f"  {n:>4}  {k}")
    if a.errors_out:
        with open(a.errors_out, "w") as fh:
            for xml, err in failing: fh.write(f"{os.path.relpath(xml, a.corpus)}\t{err}\n")
    sys.exit(0 if tot_ok == tot else 1)

if __name__ == "__main__":
    main()
