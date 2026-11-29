. ./lib.sh
rm -rf /tmp/mahara-demo && mkdir -p /tmp/mahara-demo && cd /tmp/mahara-demo
touch report.txt
run cp report.txt nodir/report.txt
run mv report.txt nodir/report.txt
run ls
run cp missing.txt report-copy.txt
run ls
