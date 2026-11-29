cd "$(dirname "$0")"; mkdir -p ../logs
for n in basics branches mistakes extra; do bash ./$n.sh > ../logs/$n.out 2>&1; done
{ git --version; uname -sr; } > ../logs/versions.log
