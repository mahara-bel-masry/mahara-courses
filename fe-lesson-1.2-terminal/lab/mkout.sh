cd "$(dirname "$0")"; mkdir -p ../logs
for n in nav files flags mistakes structure lab_solution paths predict mistakes2; do bash ./$n.sh > ../logs/$n.out 2>&1; done
{ uname -sr; bash --version | head -1; ls --version | head -1; } > ../logs/versions.log 2>&1
