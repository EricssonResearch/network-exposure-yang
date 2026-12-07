#!/usr/bin/env python3
"""Audit of the control-loop links of a corpus: does every loop link (controller / feedback / ... segment link with a source
and a destination termination point) coincide with a relation that exists in the layered model?

Classes per loop link, first match wins:
  edge          an ietf-network-topology link of some layer joins the same two termination points (either direction)
  node-edge     a topology link joins the same two nodes (other termination points)
  same-node     both ends are on the same node
  supporting    the two nodes (or termination points) are related by supporting-node / supporting-termination-point
  none          no structural or supporting relation between the two ends (the loop link abbreviates a path)
  dangling      an end names a node or termination point that does not exist in any layer
Usage: loop_link_audit.py [--corpus data/xml-corpus-fixed] [--out artifacts/yang/loop_link_audit.csv]
"""
import argparse, csv, glob, os, collections
import xml.etree.ElementTree as ET

NW = "{urn:ietf:params:xml:ns:yang:ietf-network}"; NT = "{urn:ietf:params:xml:ns:yang:ietf-network-topology}"


def local(tag): return tag.split("}")[-1]


def audit(path):
    root = ET.parse(path).getroot(); nodes = {}; tps = set(); edges = set(); node_edges = set(); sup_node = set(); sup_tp = set()
    for net in root.iter(NW + "network"):
        for node in net.findall(NW + "node"):
            nid = (node.findtext(NW + "node-id") or "").strip(); nodes[nid] = True
            for s in node.findall(NW + "supporting-node"):
                ref = (s.findtext(NW + "node-ref") or "").strip(); sup_node.add(frozenset((nid, ref)))
            for tp in node.findall(NT + "termination-point"):
                tid = (tp.findtext(NT + "tp-id") or "").strip(); tps.add((nid, tid))
                for s in tp.findall(NT + "supporting-termination-point"):
                    sup_tp.add(frozenset(((nid, tid), ((s.findtext(NT + "node-ref") or "").strip(), (s.findtext(NT + "tp-ref") or "").strip()))))
        for link in net.findall(NT + "link"):
            s = link.find(NT + "source"); d = link.find(NT + "destination")
            if s is None or d is None: continue
            a = ((s.findtext(NT + "source-node") or "").strip(), (s.findtext(NT + "source-tp") or "").strip()); b = ((d.findtext(NT + "dest-node") or "").strip(), (d.findtext(NT + "dest-tp") or "").strip())
            edges.add(frozenset((a, b))); node_edges.add(frozenset((a[0], b[0])))
    out = []
    for el in root.iter():
        if local(el.tag) != "link" or el.tag.startswith(NT): continue          # links of the control-loop module only
        s = next((c for c in el if local(c.tag) == "source"), None); d = next((c for c in el if local(c.tag) == "destination"), None)
        if s is None or d is None: continue
        get = lambda e, k: next(((c.text or "").strip() for c in e if local(c.tag) == k), "")
        a = (get(s, "source-node"), get(s, "source-tp")); b = (get(d, "dest-node"), get(d, "dest-tp"))
        if a[0] not in nodes or b[0] not in nodes or (a[1] and a not in tps) or (b[1] and b not in tps): cls = "dangling"
        elif frozenset((a, b)) in edges: cls = "edge"
        elif frozenset((a[0], b[0])) in node_edges: cls = "node-edge"
        elif a[0] == b[0]: cls = "same-node"
        elif frozenset((a[0], b[0])) in sup_node or frozenset((a, b)) in sup_tp: cls = "supporting"
        else: cls = "none"
        out.append((get(el, "link-id"), a, b, cls))
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--corpus", default="data/xml-corpus-fixed"); ap.add_argument("--out", default="artifacts/yang/loop_link_audit.csv"); a = ap.parse_args()
    rows = []; per_class = collections.Counter(); inst = collections.defaultdict(collections.Counter)
    for f in sorted(glob.glob(os.path.join(a.corpus, "**", "*.xml"), recursive=True)):
        if "/excluded/" in f: continue
        try: links = audit(f)
        except ET.ParseError: continue
        rel = os.path.relpath(f, a.corpus)
        for lid, s, d, cls in links:
            rows.append([rel, lid, s[0], s[1], d[0], d[1], cls]); per_class[cls] += 1; inst[rel][cls] += 1
    with open(a.out, "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["instance", "loop_link", "source_node", "source_tp", "dest_node", "dest_tp", "relation"]); w.writerows(rows)
    n = len(inst); print(f"{n} instances with control-loop links, {len(rows)} loop links: " + ", ".join(f"{k} {v}" for k, v in per_class.most_common()))
    for cls in ("none", "dangling"):
        k = sum(1 for c in inst.values() if c[cls]); print(f"instances with at least one '{cls}' link: {k} of {n}")
    print("instances whose loop links all coincide with an edge, a node pair with an edge, one node or a supporting relation:", sum(1 for c in inst.values() if not c["none"] and not c["dangling"]), "of", n)
    by = collections.Counter()
    for rel, c in inst.items():
        if c["none"]: by[rel.split(os.sep)[0]] += 1
    print("by class (instances with a 'none' link):", dict(by)); print("written", a.out)


if __name__ == "__main__":
    main()
