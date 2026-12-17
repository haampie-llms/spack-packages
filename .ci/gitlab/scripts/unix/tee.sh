#!/bin/sh
# Usage: tee.sh STDOUT_FILE STDERR_FILE COMMAND [ARG...]
#
# Run COMMAND, copying its stdout and stderr to the given files, and exit with
# its status.
set -e

out="$1"
err="$2"
shift 2

fifos="$(mktemp -d)"
trap 'rm -rf "$fifos"' EXIT
mkfifo "$fifos/out" "$fifos/err"
tee "$out" < "$fifos/out" &
tee "$err" < "$fifos/err" >&2 &

status=0
"$@" > "$fifos/out" 2> "$fifos/err" || status=$?
wait
exit "$status"
