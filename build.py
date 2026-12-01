#!/usr/bin/env python3
"""Ghép data/set*.json vào src/template.html -> Odoo18_Mock_Certification.html.

Mỗi file data/setN.json là một đề (danh sách câu hỏi). Chạy: python3 build.py (thêm --check để chỉ kiểm tra, không ghi file)
"""
import collections, glob, json, os, re, statistics, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "Odoo18_Mock_Certification.html")


def load():
    qs = []
    files = sorted(glob.glob(os.path.join(ROOT, "data", "set*.json")),
                   key=lambda p: int(re.search(r"set(\d+)", p).group(1)))
    for path in files:
        n = int(re.search(r"set(\d+)", path).group(1))
        for q in json.load(open(path, encoding="utf8")):
            qs.append({"set": n, **q})
    return qs


def check(qs):
    errs = []
    for q in qs:
        tag = f"set{q['set']}: {q['question'][:60]}"
        n = len(q["options"])
        if not 2 <= n <= 5 or len(set(q["options"])) != n:
            errs.append(f"cần 2–5 đáp án khác nhau - {tag}")
        if q["answer"] not in range(n):
            errs.append(f"answer phải là 0..{n - 1} - {tag}")
    dup = [k for k, v in collections.Counter(q["question"].strip().lower() for q in qs).items() if v > 1]
    errs += [f"câu hỏi trùng: {d[:80]}" for d in dup]
    return errs


def report(qs):
    by_set = collections.defaultdict(list)
    for q in qs:
        by_set[q["set"]].append(q)
    words = lambda s: len(s.split())
    print("đề  số câu  hình  từ/câu hỏi  từ/đáp án  2 lựa chọn  đúng=dài nhất  đúng=ngắn nhất")
    for n, g in sorted(by_set.items()):
        # Độ dài chỉ tính trên câu có từ 3 lựa chọn (câu Đúng/Sai, Có/Không không có ý nghĩa)
        multi = [q for q in g if len(q["options"]) >= 3] or g
        lens = [[len(o) for o in q["options"]] for q in multi]
        longest = sum(1 for q, l in zip(multi, lens) if l[q["answer"]] == max(l) and l.count(max(l)) == 1)
        shortest = sum(1 for q, l in zip(multi, lens) if l[q["answer"]] == min(l) and l.count(min(l)) == 1)
        imgs = sum(1 for q in g if q.get("image"))
        stem = statistics.median(words(q["question"]) for q in g)
        opt = statistics.median(words(o) for q in g for o in q["options"])
        two = sum(1 for q in g if len(q["options"]) == 2) / len(g)
        print(f"{n:>3} {len(g):>7} {imgs:>5} {stem:>11} {opt:>10} {two:>11.0%} {longest/len(multi):>14.0%} {shortest/len(multi):>15.0%}")


def main():
    qs = load()
    errs = check(qs)
    report(qs)
    if errs:
        print("\n".join(errs))
        sys.exit(1)
    if "--check" in sys.argv:
        return
    data = json.dumps(qs, ensure_ascii=False).replace("</", "<\\/")
    tpl = open(os.path.join(ROOT, "src", "template.html"), encoding="utf8").read()
    open(OUT, "w", encoding="utf8").write(tpl.replace("/*__QBANK__*/[]", data))
    print(f"-> {os.path.basename(OUT)} ({len(qs)} câu)")


if __name__ == "__main__":
    main()
