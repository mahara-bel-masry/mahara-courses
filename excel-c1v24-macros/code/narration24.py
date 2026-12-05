# Lesson 24 [R]: فهرس الأرقام المنطوقة، مبني على نفس قيم اللوج المتحققة (run/macro24.json و run/verify24.json).
# ما بيعيدش حساب حاجة؛ بيجمع القيم المتحققة ويسميها بأسماء النص.
import json
m = json.load(open('/downloads/dabi/x24/run/macro24.json'))
v = json.load(open('/downloads/dabi/x24/run/verify24.json'))
def pair(s):
    c, w = s.split(',')
    return {"color": int(c), "weight": int(w)}
out = {
 "red_as_integer": v["red_rgb_255_0_0_as_integer"],
 "bold_weight": v["bold_weight_in_lo"],
 "normal_weight": v["normal_weight_in_lo"],
 "before_A2": pair(m["before_A2"][0]),
 "after_A1_unchanged": pair(m["after_A1"][0]),
 "after_A2": pair(m["after_A2"][0]),
 "after_A3": pair(m["after_A3"][0]),
 "after_A4": pair(m["after_A4"][0]),
 "A5_after_rerun_same_range": pair(m["newrow_A5_after_rerun_same_range"][0]),
 "A5_after_rerun_same_range_twice": pair(m["newrow_A5_after_rerun_same_range_2"][0]),
 "A5_after_range_widened": pair(m["newrow_A5_after_range_widened"][0]),
 "total_formula": int(m["total_B6"][0]),
 "total_after_B4_1000_no_rerun": int(m["total_B6_after_changing_B4_without_rerun"][0]),
 "static_value_stays": int(m["static_B7_after_changing_B4"][0]),
 "date_serials_unchanged": [int(x) for x in v["serials_unchanged_by_format_macro"]],
 "date_before_strings": v["date_before_strings"],
 "date_after_iso": [v["lo_dates_after"]["date_after_D1"], v["lo_dates_after"]["date_after_D2"], v["lo_dates_after"]["date_after_D3"]],
 "dates_match_python": v["dates_match"],
}
json.dump(out, open('/downloads/dabi/x24/run/narration24.json','w'), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
