#!/bin/sh
set -e
for f in exp_table exp_tests exp_choice exp_lazy exp_report; do
  node "$f.cjs" > "$f.out"
done
{
  echo "runs.log"
  echo "exp_table.out: عشرين سطر، سطر لكل عملية في كل إعداد، فيه النداءات والتنفيذ والعناصر والحالة"
  echo "exp_tests.out: تمانية وعشرين سطر، سبعة اختبارات في أربع إعدادات"
  echo "exp_choice.out: أربع سطور، الإعداد اللي عدى أكتر والفارق عن اللي بعده"
  echo "exp_lazy.out: أربع سطور، الكسل في أربع حالات"
  echo "exp_report.out: خمسة سطور، أعداد التقرير والحدود"
} > runs.log
ls -1 *.cjs *.out *.log file_list.txt | sort > file_list.txt
sha256sum *.cjs *.out *.log file_list.txt regen.sh > sha256sums.txt
