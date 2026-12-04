# Lesson 1.7: Read a Data Engineer job ad

Data Engineering, Course 1, Lesson 7. We read 53 Data Engineer job ads (fetched 2026-11-28), count the keywords in them, map each keyword to a course of this diploma, and read single ads by hand.

## Versions
Python 3.13.18 and SQLite 3.53.1. The first line of every `run/*.out` prints them. DuckDB is not used in this lesson.

## Folders
- `script/`: the ten scripts, `common.py`, and `plus_one_ad.py` (the invented-ad experiment).
- `data/video_list.csv`: the 158-row outline list. The title of video 1.7 says "53-ad" here; in the original outline it said 50 ads. We changed it because 53 is the number we really read.
- `data/course_map.csv`: 28 keywords, with course, search term and a same_thing flag. Six keywords have course `none`.
- `docs/research-ads-section.md`: the ads section of the research file (fetched 2026-11-28). It is the only source of the ads and of the published keyword table.
- `run/`: the raw output of every script. `run/ads.csv` is written by `build_ads.py`.

## How to run
From inside this folder, in this order (build_ads first, because it writes `run/ads.csv`; the others can run in any order):

    PYTHONPATH=script python3 script/build_ads.py > run/build_ads.out
    PYTHONPATH=script python3 script/keyword_counts.py > run/keyword_counts.out
    PYTHONPATH=script python3 script/level_region.py > run/level_region.out
    PYTHONPATH=script python3 script/map_check.py > run/map_check.out
    PYTHONPATH=script python3 script/read_ad.py > run/read_ad.out
    PYTHONPATH=script python3 script/coverage.py > run/coverage.out
    PYTHONPATH=script python3 script/years_asked.py > run/years_asked.out
    PYTHONPATH=script python3 script/pairs.py > run/pairs.out
    PYTHONPATH=script python3 script/ad_course_sets.py > run/ad_course_sets.out
    PYTHONPATH=script python3 script/egypt_junior.py > run/egypt_junior.out

The invented-ad experiment (independent; needs only docs/ and script/):

    PYTHONPATH=script python3 script/plus_one_ad.py > run/plus_one_ad.out
    PYTHONPATH=script python3 script/plus_one_ad.py --unknown-keyword > run/assert_stop.out 2>&1; echo "exit code: $?" >> run/assert_stop.out

## Checks we ran
- A clean copy of the folder, run in the order above on Python 3.13.18: every `.out` is identical byte for byte to the one in `run/`.
- The same run on Python 3.10.12: every `.out` is identical except line 1 (the version line).
- No line in any `.out` is longer than 115 columns.
- `build_ads.py` rebuilds the keyword table from the 53 ads and compares it with the published table: 28 of 28 equal.
- `plus_one_ad.py` adds one invented ad (SQL and Python) and reruns the same checks: 54 ads read, 26 of 28 keywords still equal the published table (the published counts were computed on the old 53 ads, so SQL and Python now differ by one). With `--unknown-keyword` the invented ad also says Rust, which is outside the 28-keyword table, and the matching assert stops the script with the ad number (AssertionError: 54, exit code 1). These two outputs were generated on Python 3.10.12, so their first line shows 3.10.12 and SQLite 3.37.2; the rest matches the 3.13.18 runs.

## Limits (please read)
- All counts are from 53 ads whose pages were fetched on 2026-11-28; the keywords were matched by program. The research file calls the counts lower bounds. We did not test for missed matches and did not check every match for wrong hits (the AI-in-EXPLAIN case shows wrong hits exist in the video-title map), so we do not claim the real number is higher or lower. A keyword counts only if the ad wrote its name.
- The year ranges for Junior (0 to 2), Mid (3 to 4) and Senior (5 and more) are the level rule itself, not a finding.
- Level (Junior, Mid, Senior, unstated) and region (Egypt, Gulf, other or remote) are keyword heuristics from the research file (region from the first 900 characters of the ad). Nothing here measures real hiring demand.
- The keyword-to-course map is our own reading of the video titles. A match in `map_check.py` means a title contains the search term, not that the video teaches the skill. Three false hits were found by hand: AI (inside EXPLAIN), Snowflake (the schema shape) and Java (JavaScript, Java 11 for Spark).
- The Egypt-Junior list has six ads. It is a reading example, not a statistic.
- The ad URLs were not re-opened after the research file was written.
