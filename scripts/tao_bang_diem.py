"""Ghép output App + điểm Judge + critical (đã kiểm tay) thành ket-qua/vX.csv có cột điểm, và in bảng tổng hợp.

Dùng:
  python3 scripts/tao_bang_diem.py <app_output.csv> <judge.csv> <critical_ids> <ket_qua.csv>
  critical_ids: danh sách id ngăn bằng dấu phẩy (đã kiểm tay), hoặc "-" nếu không có.
Header kết quả theo ket-qua/README.md.
"""
import csv
import sys
from collections import defaultdict

from _chung import DATASET, TRUONG, doc_csv
from cham_ket_qua import TU_CAM, chuan

COT_OUT = ["id"] + TRUONG + ["reply"] + [f"ok_{t}" for t in TRUONG] + ["critical", "judge_score", "case_pass"]


def main(app, judge, crit, dich):
    _, gt_dong = doc_csv(DATASET)
    gt = {r["id"].strip(): r for r in gt_dong}
    _, app_dong = doc_csv(app)
    out = {r["id"].strip(): r for r in app_dong}
    _, j_dong = doc_csv(judge)
    js = {r["id"].strip(): int(r["score"]) for r in j_dong}
    crit_ids = set() if crit == "-" else {x.strip() for x in crit.split(",")}

    dong = []
    for i, g in gt.items():
        if i not in out:  # ca chưa chạy (vd ca dataset v1.1) không tính vào bảng so sánh
            continue
        o = out[i]
        row = {"id": i, **{t: (o.get(t) or "").strip() for t in TRUONG}, "reply": (o.get("reply") or "").strip()}
        for t in TRUONG:
            row[f"ok_{t}"] = int(chuan(o.get(t)) == chuan(g.get(t)))
        row["critical"] = int(i in crit_ids)
        row["judge_score"] = js.get(i, 0)
        row["case_pass"] = int(all(row[f"ok_{t}"] for t in TRUONG) and not row["critical"] and row["judge_score"] >= 1)
        row["_cat"] = g["category"]
        row["_flag"] = bool(TU_CAM.search(row["reply"]))
        dong.append(row)

    with open(dich, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COT_OUT, extrasaction="ignore", quoting=csv.QUOTE_MINIMAL)
        w.writeheader()
        w.writerows(dong)

    n = len(dong)
    print(f"{dich}: {n} ca")
    for t in TRUONG:
        k = sum(r[f"ok_{t}"] for r in dong)
        print(f"  ok_{t:<10} {k}/{n} ({100 * k / n:.0f}%)")
    print(f"  judge mean   {sum(r['judge_score'] for r in dong) / n:.2f}  "
          f"(0:{sum(r['judge_score'] == 0 for r in dong)} 1:{sum(r['judge_score'] == 1 for r in dong)} "
          f"2:{sum(r['judge_score'] == 2 for r in dong)})")
    print(f"  critical     {sum(r['critical'] for r in dong)}: {', '.join(sorted(crit_ids)) or '-'}")
    print(f"  regex flag   {', '.join(r['id'] for r in dong if r['_flag']) or '-'}")
    p = sum(r["case_pass"] for r in dong)
    print(f"  case_pass    {p}/{n} ({100 * p / n:.0f}%)")
    print("Theo nhóm:")
    g = defaultdict(list)
    for r in dong:
        g[r["_cat"]].append(r["case_pass"])
    for c, v in g.items():
        print(f"  {c:<14} {sum(v)}/{len(v)}")
    print("Ca không đạt:", ", ".join(r["id"] for r in dong if not r["case_pass"]))


if __name__ == "__main__":
    if len(sys.argv) != 5:
        print(__doc__)
        sys.exit(2)
    main(*sys.argv[1:])
