#!/bin/bash
# Runs inside a clean machine of the test cell. Installs the application in /root/tree as its documents have an administrator do it.
# Usage: install.sh <application> <core file>
# HRConvert2's own bootstrap is run where the tree has it, from the clone its documents name. Every other application is put where its
# README says, & the Engine's installer is run with no questions, which is what that bootstrap does once PHP is there.
# A release that holds no config.php, as a kit's does, has its first one written by the configuration utility.
set -u
application="$1"; core="$2"; place="/var/www/html/HRProprietary/$application"
export DEBIAN_FRONTEND=noninteractive
began=$(date +%s)
apt-get update -qq || exit 1
bootstrap="$(cd /root/tree && ls Documentation/Build/*-setup.sh 2> /dev/null | head -1)"
[ -z "$bootstrap" ] || place="/opt/$application"
mkdir -p "$place" && cp -a /root/tree/. "$place/" && cd "$place" || exit 1
if [ -z "$bootstrap" ] || [ ! -f Resources/config.php ]; then apt-get install -y -qq php-cli > /dev/null || exit 1; fi
[ -f Resources/config.php ] || yes YES | php "$core" --config --repair || exit 1
if [ -n "$bootstrap" ]; then bash "$bootstrap" -y; else php "$core" --setup --install-complete -y; fi
status=$?
echo "=== The installer exits $status after $(( $(date +%s) - began )) seconds."
exit $status
