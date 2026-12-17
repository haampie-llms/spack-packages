#!/bin/sh
# Run a command in an environment that only has the variables listed below and
# in common/ci_vars.txt, for those that are set.
set -e

ci_scripts_root="$(dirname "$0")/.."

# Unix system variables, and the runner's network config
vars="
DISPLAY
HOME
LMOD_DIR
LOGNAME
MODULEPATH
MODULEPATH_ROOT
NO_PROXY
PATH
PWD
SHELL
TERM
TMPDIR
USER
HTTPS_PROXY
HTTP_PROXY
http_proxy
https_proxy
no_proxy
$(cat "$ci_scripts_root/common/ci_vars.txt")
"

# Append NAME=VALUE to the arguments for every variable that is set ...
ncmd=$#
for var in $vars; do
  case "$var" in
    [!A-Za-z_]*|*[!A-Za-z0-9_]*)
      echo "run.sh: invalid variable name: $var" >&2
      exit 1
      ;;
  esac
  eval "is_set=\${$var+x}"
  if [ -n "$is_set" ]; then
    eval "set -- \"\$@\" \"$var=\${$var}\""
  fi
done

# ... and rotate the command to the end.
while [ "$ncmd" -gt 0 ]; do
  set -- "$@" "$1"
  shift
  ncmd=$((ncmd - 1))
done

exec env -i "$@"
