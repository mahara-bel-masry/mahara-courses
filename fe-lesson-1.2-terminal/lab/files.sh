. ./lib.sh
rm -rf /tmp/mahara-demo && mkdir -p /tmp/mahara-demo && cd /tmp/mahara-demo
run mkdir notes
run touch notes/todo.txt
run ls notes
# in the lesson you write this text in your editor and save it; the script writes it here
printf 'buy milk\ncall mom\n' > notes/todo.txt
run cat notes/todo.txt
run cp notes/todo.txt notes/todo-backup.txt
run ls notes
run mv notes/todo-backup.txt notes/old.txt
run ls notes
run rm notes/old.txt
run ls notes
