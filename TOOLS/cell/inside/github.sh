#!/bin/bash
# Laid over curl inside a machine of the test cell, it answers for GitHub, so an installation can update to a release that is not out yet.
# The newest release is the one named in /root/release.tag, & its package is /root/release.tar.gz. Anything else goes to curl itself.
address=''; output=''; previous=''
for word in "$@"; do
  case "$word" in http://*|https://*) address="$word" ;; esac
  [ "$previous" = -o ] && output="$word"
  previous="$word"
done
case "$address" in
  https://api.github.com/repos/*/releases/latest) printf '{"tag_name": "%s"}\n' "$(cat /root/release.tag)" ;;
  https://github.com/*/archive/refs/tags/"$(cat /root/release.tag)".tar.gz) cp /root/release.tar.gz "$output" ;;
  *) exec /usr/bin/curl "$@" ;;
esac
