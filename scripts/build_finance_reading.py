#!/usr/bin/env python3
"""Derive the two Chapter 27 reading figures from reviewed vector traces.

Run python3 -B scripts/build_finance_reading.py [--check]. Only the two
*-reading.svg outputs are written. No price observations are reconstructed.

The source traces and their limitations are documented in
audits/ch27-news-figures-20260921/README.md (Fed) and
audits/ch27-earnings-redraw-20260921/README.md (earnings).
"""

import argparse
from hashlib import sha256
from pathlib import Path
import xml.etree.ElementTree as ET


FIGURES = Path(__file__).resolve().parents[1] / "figures"
SOURCE_HASHES = {
    "finance-fed-announcement": "297561eb075b2eb437dd7783a67080676b19c9d2207953e7a4c3b73c8c1b8a19",
    "finance-earnings-drift-redraw": "9c0146f565d4f35eb7eb5e950fd724a869577934345d19a754f6df12a6195014",
}
SVG = "{http://www.w3.org/2000/svg}"
for prefix, uri in {
    "": SVG[1:-1],
    "xlink": "http://www.w3.org/1999/xlink",
    "dc": "http://purl.org/dc/elements/1.1/",
    "cc": "http://creativecommons.org/ns#",
    "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
}.items():
    ET.register_namespace(prefix, uri)


def element(root, name):
    item, = root.findall(f".//*[@id='{name}']")
    return item


def label(root, group):
    text, = element(root, group).iter(SVG + "text")
    return text


def style(node, **properties):
    attrs = dict(item.strip().split(": ", 1) for item in node.get("style").split(";"))
    attrs.update({key.replace("_", "-"): val for key, val in properties.items()})
    node.set("style", "; ".join(f"{key}: {val}" for key, val in attrs.items()))


def fed(root):
    # Keep the marker attached to the exact source jump. The two paths are
    # graphical coordinates from the lecture extract, with no timestamp array.
    ticks = [label(root, f"xtick_{i}") for i in range(1, 4)]
    start, event, end = [float(tick.get("x")) for tick in ticks]
    fraction = (event - start) / (end - start)
    if round(100 * fraction, 2) != 65.82:
        raise ValueError("Recheck the source announcement location.")
    for tick, value in zip(ticks, ["Open", "14:00 ET", "Close"]):
        tick.text = value
    label(root, "text_4").text = "September 18, 2013 · Uneven time scale"
    element(root, "desc").text = (
        "The S&P 500 opened at 1,705.48, rose sharply at the 14:00 ET Fed "
        "announcement and closed at 1,725.52. Horizontal spacing follows the "
        "published illustration. The marker is 65.82% of the way from open to "
        "close. A uniform 09:30–16:00 scale would place it at 69.23%. "
        "Distances on this figure cannot establish elapsed minutes."
    )
    if [len(element(root, f"LineCollection_{i}")) for i in (1, 2)] != [269, 140]:
        raise ValueError("Unexpected Fed segment counts.")


def drift(root):
    # Day 90 stays at the end of the plot. Only the irregular last tick goes.
    axis = element(root, "matplotlib.axis_1")
    end = float(label(root, "xtick_7").get("x"))
    start = float(label(root, "xtick_5").get("x"))
    axis.remove(element(root, "xtick_7"))
    if [label(root, f"xtick_{i}").text for i in range(1, 7)] != [
        "−20", "0", "20", "40", "60", "80"
    ]:
        raise ValueError("Check the earnings event scale.")

    # The source contains short segments, not ten keyed series. Only the
    # extreme ends are identifiable. Use one complete major interval plus
    # the remaining half interval as a common endpoint highlight. Test every
    # adjacent pair of columns for continuity and clearance before coloring.
    traces = element(root, "LineCollection_7")
    if len(traces) != 9307:
        raise ValueError("Unexpected earnings trace.")
    columns = {}
    for path in traces:
        move, x1, y1, line, x2, y2 = path.get("d").split()
        if (move, line) != ("M", "L"):
            raise ValueError("Unrecognized source segment.")
        if float(x1) >= start:
            columns.setdefault(float(x1), []).append((float(y1), float(y2), float(x2), path))
        style(path, stroke="#718699")
    xs = sorted(columns)
    if len(xs) != 270 or xs[0] != start:
        raise ValueError("Recheck the day 60 to 90 endpoint columns.")
    colors = {"10": "#006d76", "1": "#183b64"}
    for i, x in enumerate(xs):
        column = sorted(columns[x], key=lambda s: s[0])
        next_x = xs[i + 1] if i + 1 < len(xs) else end
        if any(s[2] != next_x for s in column):
            raise ValueError("Gap or unexpected bridge in endpoint section.")
        for rank, side in (("10", 0), ("1", -1)):
            edge = column[side]
            for other in column:
                if other is edge:
                    continue
                if min(abs(edge[k] - other[k]) for k in (0, 1)) < 7 or (
                    (edge[0] - other[0]) * (edge[1] - other[1]) <= 0
                ):
                    raise ValueError("An endpoint stroke approaches or crosses another trace.")
            if next_x != end:
                adjacent = sorted(columns[next_x], key=lambda s: s[0])[side]
                if edge[1] != adjacent[0]:
                    raise ValueError("Endpoint trace is discontinuous.")
            style(edge[3], stroke=colors[rank], stroke_width="2.1")

    for rank in range(10, 0, -1):
        tag = label(root, f"text_{27 - rank}")
        if tag.text != str(rank):
            raise ValueError("Recheck the endpoint labels.")
        if str(rank) in colors:
            style(tag, fill=colors[str(rank)], font_weight="bold", font_size="14px")
        else:
            style(tag, fill="#506578")

    element(root, "desc").text = (
        "Approximate graphical tracing of ten earnings-surprise groups from "
        "Rendleman, Jones and Latané (1982). Cumulative average excess returns "
        "separate before announcement day zero and continue to diverge through "
        "day 90. The two darker ends help locate decile 10, the most favorable "
        "surprises, and decile 1, the least favorable. The change in ink only "
        "identifies the endpoints. Earlier intersections retain one color. "
        "Short straight segments bridge the source announcement marker."
    )


def derive(name, revise, check):
    source = (FIGURES / f"{name}.svg").read_bytes()
    if sha256(source).hexdigest() != SOURCE_HASHES[name]:
        raise ValueError(f"{name} changed. Inspect the new trace before restyling it.")
    tree = ET.fromstring(source)
    # Compare every original coordinate string, including grid, pre-event
    # traces, marker bridges, axis extents and chart bounds, after round-trip.
    geometry = [p.get("d") for p in tree.iter(SVG + "path")]
    revise(tree)
    data = ET.tostring(tree, encoding="utf-8", xml_declaration=True) + b"\n"
    reopened = ET.fromstring(data)
    if [p.get("d") for p in reopened.iter(SVG + "path")] != geometry:
        raise ValueError(f"Geometry changed in {name}.")
    ids = [tag.get("id") for tag in reopened.iter() if tag.get("id")]
    if len(ids) != len(set(ids)):
        raise ValueError(f"Repeated SVG identifier in {name}.")
    dest = FIGURES / f"{name}-reading.svg"
    if not check:
        dest.write_bytes(data)
    if dest.read_bytes() != data:
        raise ValueError(f"{dest.name} is stale.")
    print(f"{dest.name} passed with {len(geometry)} unchanged paths.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare without writing.")
    args = parser.parse_args()
    derive("finance-fed-announcement", fed, args.check)
    derive("finance-earnings-drift-redraw", drift, args.check)
