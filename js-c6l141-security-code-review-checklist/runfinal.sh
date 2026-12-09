set -e
cd "$(dirname "$0")"
mkdir -p ../final_runs
node ex_scan.cjs > ../final_runs/ex_scan.out
node ex_rank.cjs > ../final_runs/ex_rank.out
node ex_report.cjs > ../final_runs/ex_report.out
