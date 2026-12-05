#!/bin/sh
set -e
for f in exp_table exp_tests exp_choice exp_async exp_report; do
  node "$f.cjs" > "$f.out"
done
{
  echo "runs.log"
  echo "exp_table.out: عشرين سطر، سطر لكل عملية في كل طريقة، فيه النتيجة والسحب والتطابق"
  echo "exp_tests.out: تمانية وعشرين سطر، سبعة اختبارات في أربع طرق"
  echo "exp_choice.out: أربع سطور، الطريقة اللي عدت أكثر والفارق عن اللي بعدها"
  echo "exp_async.out: أربع سطور، المسار غير المتزامن والمسار المتزامن"
  echo "exp_report.out: خمسة سطور، أعداد التقرير والحدود"
} > runs.log
ls -1 *.cjs *.out *.log file_list.txt | sort > file_list.txt
sha256sum *.cjs *.out *.log file_list.txt regen.sh > sha256sums.txt
