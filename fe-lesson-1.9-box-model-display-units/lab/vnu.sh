. ./lib.sh
cd "$(dirname "$0")/pages"
"$JAVA17" -jar /tmp/vnu/node_modules/vnu-jar/build/dist/vnu.jar --version 2>&1 | head -1
for f in boxes cards overflow grid; do vnu $f.html; done
