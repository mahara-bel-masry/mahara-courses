set -e
cd "$(dirname "$0")"
mkdir -p final_runs
for ex in ex_contexts ex_escape ex_attack ex_check ex_report; do
  node $ex.cjs > final_runs/$ex.out
  node $ex.cjs > final_runs/$ex.out2
  if cmp -s final_runs/$ex.out final_runs/$ex.out2; then
    echo "stable $ex.out exit=0" >> final_runs/runs.log
  else
    echo "drift $ex.out" >> final_runs/runs.log
  fi
  rm -f final_runs/$ex.out2
done
node --version >> final_runs/runs.log
git --version >> final_runs/runs.log
echo FINAL >> final_runs/runs.log
