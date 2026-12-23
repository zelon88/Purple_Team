<?php
// Runs inside a machine of the test cell, by upgrade.sh. Reads & changes an installation's config.php as an administrator would.
// Usage: php settings.php list <config.php>      Every setting & its value, one on a line.
//        php settings.php change <config.php>    Changes one number, one text & one switch, each on a line of its own, & turns updates on.
// It changes no array: an update by a version whose Engine is older than v5.1.7 puts those back to their default, as NCR-0043 has it.
$file = $argv[2];
// A config.php answers only to its own core, which says so by $CoreLoaded.
$read = function ($file) {
  $CoreLoaded = TRUE;
  include $file;
  unset($CoreLoaded);
  return array_filter(get_defined_vars(), function ($name) { return preg_match('/^[A-Z][A-Za-z0-9]+$/', $name) === 1; }, ARRAY_FILTER_USE_KEY); };
$settings = $read($file);
if ($argv[1] === 'list') {
  ksort($settings);
  foreach ($settings as $name => $value) echo $name, "\t", json_encode($value, JSON_UNESCAPED_SLASHES), "\n";
  exit(0); }
$text = file_get_contents($file);
$changed = array();
foreach ($settings as $name => $value) {
  $kind = gettype($value);
  if (isset($changed[$kind])) continue;
  if (preg_match('/^\$'.$name.'\s*=\s*([^;\n]*);[ \t]*$/m', $text, $found) !== 1) continue;
  if ($kind === 'integer' && $value > 0 && preg_match('/Maximum|Limit|Days|Minutes/', $name) === 1) $new = (string)($value + 1);
  else if ($kind === 'string' && in_array($name, array('ApplicationTitle', 'TOSURL', 'PPURL'), TRUE)) $new = "'Kept by the upgrade'";
  else if ($kind === 'boolean' && $name === 'Verbose') $new = $value ? 'FALSE' : 'TRUE';
  else continue;
  $text = str_replace($found[0], '$'.$name.' = '.$new.';', $text);
  $changed[$kind] = $name; }
$text = preg_replace('/^\$EnableAutoUpdates\s*=\s*FALSE;/m', '$EnableAutoUpdates = TRUE;', $text, 1, $updates);
file_put_contents($file, $text);
echo 'Changed as an administrator would: ', implode(', ', $changed), $updates === 1 ? ' & EnableAutoUpdates' : '', ".\n";
exit(count($changed) > 0 ? 0 : 1);
