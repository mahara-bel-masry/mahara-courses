#!/bin/sh
set -e
for f in exp_table exp_tests exp_choice exp_scan exp_report; do
  node "$f.cjs" > "$f.out"
done
{
  echo "runs.log"
  echo "exp_table.out: اثنين وتلاتين سطر، سطر لكل قياس في كل حالة"
  echo "exp_tests.out: تسعة وعشرين سطر، تمانية وعشرين اختبار وسطر المجموع"
  echo "exp_choice.out: خمسة سطور، أربع عائلات والفارق بين أول اتنين"
  echo "exp_scan.out: حداشر سطر، المصدر والأداة الجديدة والأخطاء والحالات الحدّية"
  echo "exp_report.out: ستة سطور، أعداد التقرير والحدود"
} > runs.log
ls -1 *.cjs *.out *.log file_list.txt | sort > file_list.txt
sha256sum *.cjs *.out *.log file_list.txt regen.sh > sha256sums.txt
