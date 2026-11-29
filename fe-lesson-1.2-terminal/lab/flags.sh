. ./lib.sh
rm -rf /tmp/mahara-demo && mkdir -p /tmp/mahara-demo && cd /tmp/mahara-demo
mkdir site && mkdir site/css && touch site/index.html site/css/style.css && touch .hidden-note
run ls
run ls -a
run ls -l site
run ls -R site
run cp site site-copy
run cp -r site site-copy
run ls site-copy
run rm site-copy
run rm -r site-copy
run ls
