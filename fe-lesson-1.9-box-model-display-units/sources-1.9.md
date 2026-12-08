# Sources for FE 1.9 (fetched 2026-11-30)
Raw fetched pages saved at sources/mdn-boxmodel-units.md and sources/mdn-display.md.

Quoted exactly in the script (verified verbatim by script against the sources, 0 misses):
- Box model page: "Everything in CSS has a box around it" / "By default, browsers use the standard box model." / "The margin is not counted towards the actual size of the box" / "In the alternative box model, any width is the width of the visible box on the page." / "Two positive margins will combine to become one margin." / "Its size will be equal to the largest individual margin." / "The box will break onto a new line." / "The box will not break onto a new line."
- Values and units page: "Relative length units are relative to something else." / "Percentage values are always relative to another quantity." / "my parent element's font-size" / "my own font-size"

Paraphrased from the same pages (no quote marks): block box fills available width and respects width/height; inline top/bottom margins have no effect; the html border-box plus inherit pattern as a common developer choice; negative margins overlap; two negative margins collapse to the smallest, mixed signs subtract; the nested-lists em compounding example; rem stands for root em; vw is a percentage of the viewport width; inline-block combines both behaviours (also in the display reference page).

Numbers in narration: every measured value is in logs/checks.out (13 PASS lines: case1 410x210, case2 350x150, case3 gap 50, case4 inline equals plain span, case5 40px font and 40px padding, case6 30px, case7 200, case8 320, exercise A 260, exercise B 200, exercise gap 40). The viewport width 1280 is set by the test script (checks.mjs). Chrome version and vnu version in logs/checks.out and logs/vnu.out. The span used size (87.21875 x 22) is logged but not voiced; the narration says only that it equals the plain span.

Tested: Chrome 157.0.8103.78 on Linux (real run via Playwright), vnu 26.11.28, Node v22.23.5. One lab page (lab/pages/boxes.html, passes vnu).
Not tested: other browsers, negative margins, margin auto, inline-block, flex/grid display values, physical-device pixel scaling, printing units (cm, in, pt).

The p12 scenario is invented and says so (متخيّل); its numbers reuse the logged case1/case2 behaviour.
