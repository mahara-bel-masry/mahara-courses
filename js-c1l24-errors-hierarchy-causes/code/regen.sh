#!/bin/sh
set -e
for f in exp_table exp_tests exp_choice exp_scan exp_report; do
  node "$f.cjs" > "$f.out"
done
{
  echo "runs.log"
  echo "exp_table.out: اثنين وتلاتين سطر، سطر لكل قياس في كل حالة"
  echo "exp_tests.out: تمانية وعشرين سطر، سبعة اختبارات في أربع عائلات"
  echo "exp_choice.out: أربع سطور، العائلة اللي عدت أكثر والفارق عن اللي بعدها"
  echo "exp_scan.out: حداشر سطر، وجود Error.isError والحالات التمانية والسلسلة"
  echo "exp_report.out: ستة سطور، أعداد التقرير والحدود"
} > runs.log
ls -1 *.cjs *.out *.log file_list.txt | sort > file_list.txt
sha256sum *.cjs *.out *.log file_list.txt regen.sh > sha256sums.txt
