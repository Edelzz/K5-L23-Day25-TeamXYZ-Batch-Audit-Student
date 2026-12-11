"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def batch_rule_base(lot, ctx):
    """Example: median box base per class against REF_BASE. Threshold 0.25 m is a placeholder."""
    evidence, flag = {}, False
    for cls, ref in REF_BASE.items():
        values = [base(b) for b in lot if b["label"] == cls]
        if len(values) < 5:
            continue
        median = round(statistics.median(values), 3)
        evidence[f"median_base_{cls.lower()}"] = median
        evidence[f"n_{cls.lower()}"] = len(values)
        evidence[f"ref_{cls.lower()}"] = ref
    # Group change: evidence only. The ground under each lot's 6 frames differs, so a base far from
    # REF_BASE is not by itself a lifted lot; batch_rule_ground decides L-Z against ctx.ground_z.
    return {"flag": flag, "type": "L-NONE", "evidence": evidence}


# ---- Group lot rules (TeamXYZ, P2). Thresholds come from ket-qua/audit_plan.md. ----
# Every rule compares one lot with the median of the OTHER lots (same model), because a whole-lot
# defect shows up as one lot standing apart; it also checks Table 4.3 / ground / points so a lot that
# merely differs from the others (e.g. lo2 without pp_score) is not flagged by comparison alone.

MIN_N = 20            # boxes of a class a lot needs before a lot rule judges that class
Z_GROUND = 0.20       # |median(base - ground)| that counts as a lifted / sunk lot (m)
Z_PEER = 0.15         # ... and it must also differ this much from the other lots (m)
SIZE_PEER = 0.08      # a dimension differing > 8 % from the other lots
SIZE_TABLE_DROP = 0.25  # share inside Table 4.3 lower than the other lots by > 25 points
XY_PEER = 0.20        # median (box centre - point centroid) differing > 0.20 m from the other lots
XY_MIN_PTS = 20
YAW_RATIO, YAW_MIN = 1.5, 0.30
PEERS = {}            # lot name -> stats, filled by run() before any lot rule is called


def yaw_gap(a, b):
    d = abs(a - b) % math.tau
    return min(d, math.tau - d)


def nearest(box, ctx, radius, label):
    near = [o for o in ctx.neighbors(box, radius) if o["label"] == label]
    return min(near, key=lambda o: math.hypot(o["x"] - box["x"], o["y"] - box["y"])) if near else None


def med(values):
    values = [v for v in values if v is not None]
    return round(statistics.median(values), 3) if values else None


def sym_shift(pairs):
    """Shift of box centres vs point centroids along one axis, with the sensor bias cancelled.

    LiDAR sees only the near side of an object, so the centroid sits closer to the sensor and
    (centre - centroid) points away from it: positive on the + side, negative on the - side.
    A lot-wide shift has the same sign on both sides, so the mean of the two side medians keeps
    the shift and drops the bias. Falls back to the plain median when one side has < 5 boxes."""
    pos = [d for c, d in pairs if c > 0]
    neg = [d for c, d in pairs if c < 0]
    if len(pos) >= 5 and len(neg) >= 5:
        return round((statistics.median(pos) + statistics.median(neg)) / 2, 3)
    return med(d for _, d in pairs)


def lot_stats(lot, ctx):
    """Per-class numbers of one lot, used by every lot rule and printed into the report."""
    out = {}
    for cls in SIZES:
        group = [b for b in lot if b["label"] == cls]
        if len(group) < 5:
            continue
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        gaps, dxs, dys = [], [], []
        for b in group:
            ground = ctx.ground_z(b)
            if ground is not None:
                gaps.append(base(b) - ground)
            pts = ctx.points_in(b)
            if len(pts) >= XY_MIN_PTS:
                dxs.append((b["x"], b["x"] - float(pts[:, 0].mean())))
                dys.append((b["y"], b["y"] - float(pts[:, 1].mean())))
        rev = tot = 0
        if cls == "Cyclist":
            for b in group:
                car = nearest(b, ctx, 8.0, "Car")
                if car is not None:
                    tot += 1
                    rev += yaw_gap(b["yaw"], car["yaw"]) > math.radians(135)
        out[cls] = {
            "n": len(group), "l": med(b["l"] for b in group), "w": med(b["w"] for b in group),
            "h": med(b["h"] for b in group), "in_table": round(inside / len(group), 2),
            "base": med(base(b) for b in group),
            "base_minus_ground": med(gaps), "n_ground": len(gaps),
            "dx_centroid": sym_shift(dxs), "dy_centroid": sym_shift(dys), "n_xy": len(dxs),
            "dx_raw": med(d for _, d in dxs), "dy_raw": med(d for _, d in dys),
            "yaw_rev": round(rev / tot, 2) if tot else None, "n_yaw_pairs": tot,
        }
    return out


def peer_median(name, cls, key):
    vals = [s[cls][key] for lot, s in PEERS.items() if lot != name and cls in s and s[cls][key] is not None]
    return round(statistics.median(vals), 3) if vals else None


def batch_rule_ground(lot, ctx):
    """L-Z: box bases sit above/below the ground around them, and unlike the other lots."""
    evidence, flag, dz = dict(batch_rule_base(lot, ctx)["evidence"]), False, []
    for cls, s in PEERS[ctx.name].items():
        gap, peer = s["base_minus_ground"], peer_median(ctx.name, cls, "base_minus_ground")
        if gap is None or peer is None or s["n_ground"] < 5:
            continue
        evidence[f"{cls}_base_minus_ground"] = gap
        evidence[f"{cls}_peer_median"] = peer
        evidence[f"{cls}_n_ground"] = s["n_ground"]
        if s["n"] >= max(5, min(MIN_N, len(lot) // 2)) and abs(gap) > Z_GROUND and abs(gap - peer) > Z_PEER:
            flag = True
            dz.append(-(gap - peer))  # remove only the part the other lots of the same model do not have
            evidence[f"{cls}_flag"] = True
    if flag:
        evidence["suggest_dz"] = round(statistics.median(dz), 2)
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def batch_rule_size(lot, ctx):
    """L-SIZE: a class is scaled vs the other lots AND falls out of Table 4.3 much more often."""
    evidence, flag = {}, False
    for cls, s in PEERS[ctx.name].items():
        if s["n"] < MIN_N:
            continue
        ratios = {}
        for k in "lwh":
            peer = peer_median(ctx.name, cls, k)
            if peer:
                ratios[k] = round(peer / s[k], 3)
        peer_in = peer_median(ctx.name, cls, "in_table")
        off = [k for k, r in ratios.items() if abs(r - 1) > SIZE_PEER]
        evidence[f"{cls}_lwh"] = [s["l"], s["w"], s["h"]]
        evidence[f"{cls}_in_table"] = s["in_table"]
        evidence[f"{cls}_peer_in_table"] = peer_in
        # a lot scaled on purpose moves all three dimensions the same way by about the same factor
        same_way = len(ratios) == 3 and (all(r > 1 for r in ratios.values()) or all(r < 1 for r in ratios.values()))
        uniform = len(ratios) == 3 and max(ratios.values()) - min(ratios.values()) <= 0.10
        evidence[f"{cls}_peer_ratio_lwh"] = [ratios.get(k) for k in "lwh"]
        if (len(off) >= 2 and same_way and uniform and peer_in is not None
                and peer_in - s["in_table"] > SIZE_TABLE_DROP):
            flag = True
            evidence[f"{cls}_flag"] = True
            evidence[f"{cls}_suggest_scale_lwh"] = [ratios.get(k) for k in "lwh"]
            evidence[f"{cls}_suggest_scale"] = round(statistics.median(ratios.values()), 2)
    return {"flag": flag, "type": "L-SIZE" if flag else "L-NONE", "evidence": evidence}


def batch_rule_xy(lot, ctx):
    """L-XY: box centres shifted the same way from the LiDAR points inside them, unlike the other lots."""
    evidence, flag = {}, False
    for cls, s in PEERS[ctx.name].items():
        if s["n_xy"] < 10:
            continue
        px, py = peer_median(ctx.name, cls, "dx_centroid"), peer_median(ctx.name, cls, "dy_centroid")
        if px is None or py is None:
            continue
        ddx, ddy = s["dx_centroid"] - px, s["dy_centroid"] - py
        evidence[f"{cls}_dxdy_centroid"] = [s["dx_centroid"], s["dy_centroid"]]
        evidence[f"{cls}_peer_dxdy"] = [px, py]
        evidence[f"{cls}_n_xy"] = s["n_xy"]
        if math.hypot(ddx, ddy) > XY_PEER:
            flag = True
            evidence[f"{cls}_flag"] = True
            evidence[f"{cls}_suggest_dxdy"] = [round(-ddx, 2), round(-ddy, 2)]
    return {"flag": flag, "type": "L-XY" if flag else "L-NONE", "evidence": evidence}


def batch_rule_yaw(lot, ctx):
    """L-YAW sign: share of Cyclists > 135 deg from the nearest Car within 8 m. Needs camera checks."""
    s = PEERS[ctx.name].get("Cyclist")
    if not s or s["yaw_rev"] is None or s["n_yaw_pairs"] < 5:
        return {"flag": False, "type": "L-NONE", "evidence": {}}
    peer = peer_median(ctx.name, "Cyclist", "yaw_rev")
    evidence = {"Cyclist_yaw_rev": s["yaw_rev"], "Cyclist_n_pairs": s["n_yaw_pairs"], "peer_median": peer}
    flag = peer is not None and s["yaw_rev"] > YAW_MIN and s["yaw_rev"] > YAW_RATIO * peer
    return {"flag": flag, "type": "L-YAW" if flag else "L-NONE", "evidence": evidence}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    loaded = {}
    PEERS.clear()
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        ctx.name = name
        loaded[name] = (boxes, ctx)
        PEERS[name] = lot_stats(boxes, ctx)
    report, flags, table = [], [], []
    for name, (boxes, ctx) in loaded.items():
        codes = {}
        for box in boxes:
            for rule_name, rule in box_rules:
                for code in rule(box, ctx):
                    flags.append((name, box["frame"], box["box_id"], box["label"], code, rule_name))
                    codes[code] = codes.get(code, 0) + 1
        entries, seen = [], {}
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            seen[rule_name] = result.get("evidence", {})
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        rates = {f"rate_{c}": round(n / len(boxes), 3) for c, n in sorted(codes.items())} if boxes else {}
        if not entries:
            entries = [{"lot": name, "flag": False, "type": "L-NONE",
                        "evidence": {"n_boxes": len(boxes), **rates, "rules": seen}}]
        else:
            for entry in entries:
                entry["evidence"] = {"n_boxes": len(boxes), **rates, **entry["evidence"]}
        report.extend(entries)
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
