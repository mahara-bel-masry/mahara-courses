set -e
cd "$(dirname "$0")"
mkdir -p ../final_runs
for i in 1 2 3; do node ex_review.cjs > ../final_runs/try$i.txt; done
cp ../final_runs/try1.txt ../final_runs/ex_review.out
if cmp -s ../final_runs/try1.txt ../final_runs/try2.txt && cmp -s ../final_runs/try2.txt ../final_runs/try3.txt; then echo "identical=3/3"; else echo "identical=0/3"; fi
echo "runs=3" > ../final_runs/runs.log
echo "node $(node -v)" >> ../final_runs/runs.log
echo "$(git --version)" >> ../final_runs/runs.log
echo FINAL >> ../final_runs/runs.log
rm -f ../final_runs/try1.txt ../final_runs/try2.txt ../final_runs/try3.txt
cat ../final_runs/ex_review.out ../final_runs/runs.log
