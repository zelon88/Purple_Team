#!/bin/bash
# Runs inside a machine of the test cell. Starts the web server, asks the installation how it is, & asks for its page.
# Usage: look.sh <application> <core file> <what its address answers a stranger, as 200>
application="$1"; core="$2"; expected="$3"
apachectl start > /dev/null 2>&1
cd "/var/www/html/HRProprietary/$application" || exit 1
php "$core" -v; status=$?
page=$(curl -q -s -o /dev/null -w '%{http_code}' "http://localhost/HRProprietary/$application/$core")
echo "=== -v exits $status & the page answers $page."
[ $status = 0 ] && [ "$page" = "$expected" ]
