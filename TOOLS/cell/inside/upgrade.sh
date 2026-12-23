#!/bin/bash
# Runs inside a machine of the test cell that holds the version people run today. Upgrades it, & says what the upgrade did to what was there.
# Usage: upgrade.sh <application> <core file> hand|self <what its address answers a stranger, as 200>
#   hand    As the documents say: the release is unpacked over the installation, which keeps its config.php, then --config --repair & -fp.
#   self    By -u, with github.sh answering for GitHub.
# /root/release.tar.gz is the new release, packed as GitHub packs a tag.
# Exit 0: nothing an administrator had was lost, & -v complains of nothing new. 3: nothing was lost, but -v has something new to say.
# Anything else: something was lost, or a step failed. ConfigVersion is the file's own, & no administrator's.
set -u
application="$1"; core="$2"; way="$3"; expected="$4"
installed="/DATA/$application/Application"; hosted="/var/www/html/HRProprietary/$application"; config="$installed/Resources/config.php"
report() { ( cd "$hosted" && php "$core" -v ) 2>&1; }
apachectl start > /dev/null 2>&1
php /root/settings.php change "$config" || { echo "=== No setting could be changed, so nothing is shown."; exit 1; }
( cd "$hosted" && yes '' | php "$core" --account --add kept kept@example.invalid ) > /root/account.txt 2>&1
accounts() { ( cd "$hosted" && php "$core" --account --list ) 2>&1 | grep -c '\bkept\b'; }
php /root/settings.php list "$config" > /root/settings-before; report > /root/v-before; before=$(accounts)
if [ "$way" = hand ]; then
  tar --touch -xzf /root/release.tar.gz --strip-components=1 -C "$installed" --exclude='*/Resources/config.php' --exclude='*/.github' || exit 1
  yes YES | php "$installed/$core" --config --repair || { echo "=== --config --repair exits $?."; exit 1; }
  php "$installed/$core" -fp || { echo "=== -fp exits $?."; exit 1; }
else
  ( cd "$hosted" && php "$core" -u ) || { echo "=== -u exits $?."; exit 1; }
fi
php /root/settings.php list "$config" > /root/settings-after; report > /root/v-after; after=$(accounts)
echo '=== Settings that differ: < is before the upgrade, > is after it.'
diff /root/settings-before /root/settings-after | grep '^[<>]' | cut -c1-220
lost=$(diff /root/settings-before /root/settings-after | grep '^<' | grep -vc 'ConfigVersion')
new=$(( $(diff /root/settings-before /root/settings-after | grep '^>' | grep -vc 'ConfigVersion') - lost ))
echo '=== What -v did not complain of before & does now.'
# Two versions may word one complaint differently, so what is compared is what each is about.
trouble() { grep -E '^  \S.*(FAILED|MISSING|ABSENT|NOT READY)|^WARNING' "$1" | sed -E 's/^WARNING!!! [0-9]+,[^:]*: (.{0,60}).*/\1/; s/^  (\S.*\S)  +(FAILED|MISSING|ABSENT|NOT READY).*/\1/; s/, .*//' | sort -u; }
comm -13 <(trouble /root/v-before) <(trouble /root/v-after) | tee /root/worse
page=$(curl -q -s -o /dev/null -w '%{http_code}' "http://localhost/HRProprietary/$application/$core")
worse="$(paste -sd ';' /root/worse | sed 's/;/; /g' | cut -c1-120)"
echo "=== $lost setting(s) lost or changed, $new new. Accounts: $before before, $after after. The page answers $page. -v complains of ${worse:-nothing new}."
[ "$lost" = 0 ] && [ "$before" = "$after" ] && [ "$page" = "$expected" ] || exit 1
[ ! -s /root/worse ] || exit 3
