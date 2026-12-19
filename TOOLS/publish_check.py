#!/usr/bin/env python3
# Purple Team publish check.
# Fails when a product's newest GitHub release has not reached its Docker image: Docker Hub has no
# tag of that version, or Docker Hub's 'latest' is another image. A release has GRACE_HOURS to publish.
#
# Usage:  python3 TOOLS/publish_check.py
#           Reads GitHub & Docker Hub. GITHUB_TOKEN, when set, is sent to GitHub only.
#         python3 TOOLS/publish_check.py --from DIR [--now 2026-12-18T12:00:00Z]
#           Reads saved answers instead, for the negative tests: DIR/<Repository>/release.json, &
#           DIR/<Repository>/<tag>.json for each Docker Hub tag. A missing tag file is a tag Docker Hub
#           does not have. --now sets the time the grace period is judged by.
#
# Exit 0: each product's newest release is on Docker Hub as its 'latest', or is within its grace period.
# Exit 1: past the grace period, a release is missing from Docker Hub, or 'latest' is another image.
# Exit 2: GitHub or Docker Hub could not be read, or an answer could not be understood.

import datetime
import json
import os
import sys
import urllib.error
import urllib.request

IMAGES = (('HRConvert2', 'zelon88/hrconvert2'),)
GRACE_HOURS = 6


class Unreadable(Exception):
  pass


def fetchJson(url, token=''):
  request = urllib.request.Request(url, headers={'User-Agent': 'Purple-Team-publish-check', 'Accept': 'application/json'})
  if token:
    request.add_header('Authorization', 'Bearer ' + token)
  try:
    with urllib.request.urlopen(request, timeout=30) as response:
      return json.loads(response.read().decode('utf-8'))
  except urllib.error.HTTPError as error:
    if error.code == 404:
      return None
    raise Unreadable(url + ' answered ' + str(error.code))
  except (urllib.error.URLError, OSError, ValueError) as error:
    raise Unreadable(url + ': ' + str(error))


def readSaved(path):
  if not os.path.exists(path):
    return None
  try:
    with open(path, 'r', encoding='utf-8') as handle:
      return json.load(handle)
  except (OSError, ValueError) as error:
    raise Unreadable(path + ': ' + str(error))


def parseTime(text):
  try:
    return datetime.datetime.strptime(text, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=datetime.timezone.utc)
  except (TypeError, ValueError):
    raise Unreadable('A release time could not be read: ' + repr(text))


def main():
  arguments = sys.argv[1:]
  savedRoot, now = '', datetime.datetime.now(datetime.timezone.utc)
  while arguments:
    flag = arguments.pop(0)
    if flag in ('--from', '--now') and arguments:
      value = arguments.pop(0)
      if flag == '--from':
        savedRoot = value
      else:
        try:
          now = parseTime(value)
        except Unreadable as error:
          print(str(error), file=sys.stderr)
          return 2
    else:
      print('Unknown argument: ' + flag, file=sys.stderr)
      return 2
  token = os.environ.get('GITHUB_TOKEN', '')
  failures = 0
  for repository, image in IMAGES:
    try:
      if savedRoot:
        release = readSaved(os.path.join(savedRoot, repository, 'release.json'))
        getTag = lambda tag: readSaved(os.path.join(savedRoot, repository, tag + '.json'))
      else:
        release = fetchJson('https://api.github.com/repos/zelon88/' + repository + '/releases/latest', token)
        getTag = lambda tag: fetchJson('https://hub.docker.com/v2/repositories/' + image + '/tags/' + tag)
      if not release or not release.get('tag_name'):
        raise Unreadable(repository + ' has no release to check.')
      version = release['tag_name']
      published = parseTime(release.get('published_at'))
      versionTag, latestTag = getTag(version), getTag('latest')
    except Unreadable as error:
      print('ERROR ' + repository + '  ' + str(error), file=sys.stderr)
      return 2
    if versionTag is None:
      problem = 'Docker Hub has no ' + version + ' tag for ' + image + '.'
    elif not versionTag.get('digest') or latestTag is None or latestTag.get('digest') != versionTag.get('digest'):
      problem = 'Docker Hub\'s latest for ' + image + ' is not ' + version + '.'
    else:
      print('PASS  ' + repository + '  ' + version + ' is on Docker Hub as ' + image + ':latest.')
      continue
    hours = (now - published).total_seconds() / 3600
    if hours < GRACE_HOURS:
      print('WAIT  ' + repository + '  ' + problem + ' ' + version + ' was released ' + str(round(hours, 1)) + ' hour(s) ago, within the ' + str(GRACE_HOURS) + ' hour grace period.')
      continue
    print('FAIL  ' + repository + '  ' + problem + ' ' + version + ' was released ' + str(round(hours, 1)) + ' hour(s) ago. Check the publish job of its docker-build run.')
    failures += 1
  print(str(len(IMAGES)) + ' image(s) checked, ' + str(failures) + ' failure(s).')
  return 1 if failures else 0


if __name__ == '__main__':
  sys.exit(main())
