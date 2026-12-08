VNU="java -jar /tmp/vnu/node_modules/vnu-jar/build/dist/vnu.jar"
JAVA17=/tmp/vnu/jdk-17.0.17+10-jre/bin/java
vnu() { printf '$ vnu %s\n' "$*"; "$JAVA17" -jar /tmp/vnu/node_modules/vnu-jar/build/dist/vnu.jar "$@" 2>&1; echo "exit code: $?"; }
