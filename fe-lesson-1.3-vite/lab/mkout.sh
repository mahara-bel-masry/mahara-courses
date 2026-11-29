cd "$(dirname "$0")"; mkdir -p ../logs
for n in versions create install build dev mistakes install-after-lock scripts mistakes2 tour edit; do bash ./$n.sh > ../logs/$n.out 2>&1; done
