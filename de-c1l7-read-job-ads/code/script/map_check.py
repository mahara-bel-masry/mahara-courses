# Lesson 1.7: for each keyword, the course we claim and the video titles that really contain the search term.
import csv
from common import versions
versions()
videos = list(csv.DictReader(open("data/video_list.csv", encoding="utf-8")))
rows = list(csv.DictReader(open("data/course_map.csv", encoding="utf-8")))
print("videos in the list:", len(videos))
for r in rows:
    hits = [v["id"] for v in videos if r["term"] in v["title"]]
    ok = "ok" if r["course"] != "none" and any(h.split(".")[0] == r["course"] for h in hits) else "-"
    head = f"{r['keyword'][:22]:22} | course {r['course']:>4} | term {r['term']:16}"
    print(head, f"| hits {len(hits):2} | {ok}", hits[:4])
no = [r for r in rows if r["course"] == "none"]
word_only = [r["keyword"][:12] for r in no if any(r["term"] in v["title"] for v in videos)]
print("mapped to a course:", len(rows) - len(no), "| no course:", len(no))
print("no course, but the word appears in a title:", word_only)
