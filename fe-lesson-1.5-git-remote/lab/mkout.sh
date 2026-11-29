cd "$(dirname "$0")"; mkdir -p ../logs
bash ./setup.sh
for n in remote clone conflict branch mistakes; do bash ./$n.sh > ../logs/$n.out 2>&1; done
{ git --version; uname -sr; } > ../logs/versions.log
