#!/bin/bash
# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

set -euo pipefail

job_name=${1:?expected a unique Slurm job name}
log_dir=${2:?expected a log directory in the shared checkout}
mkdir -p "$log_dir"
log_dir=$(realpath "$log_dir")
job_id_file="$log_dir/slurm-job.id"
build_log="$log_dir/slurm-smoke.log"
checkout=$(pwd -P)
batch_script="$checkout/.ci/github/testcluster/slurm-smoke.sh"

cancel_slurm_job() {
  local job_id=''
  local -a job_ids=()
  if [[ -s $job_id_file ]]; then
    IFS=';' read -r job_id _ < "$job_id_file" || true
  fi
  if [[ $job_id =~ ^[0-9]+$ ]]; then
    job_ids+=("$job_id")
  fi
  # Match this run's unique name even if the submission has not recorded its ID.
  timeout -k 1s 4s scancel --quiet --user="$(id -un)" \
    --name="$job_name" "${job_ids[@]}" || true
}

exit_on_signal() {
  local status=$1
  trap '' INT TERM
  if [[ -n ${waiter_pid:-} ]]; then
    # Give sbatch a moment to record the ID if cancellation races submission.
    if [[ ! -s $job_id_file ]] && kill -0 "$waiter_pid" 2>/dev/null; then
      sleep 1
    fi
    cancel_slurm_job
    kill -TERM "$waiter_pid" 2>/dev/null || true
  fi
  exit "$status"
}

trap 'exit_on_signal 130' INT
trap 'exit_on_signal 143' TERM
# Keep the runner host separate from jobs so the Slurm epilog can't stop the runner.
stdbuf -oL sbatch --parsable --wait --export=NIL --no-requeue \
  --job-name="$job_name" --account=spackci0_0001 --partition=cpu_test \
  --exclude=hpc-dev-cpu01,hpc-dev-cpu02,hpc-dev-cpu04 \
  --nodes=1 --ntasks=1 --cpus-per-task=16 --mem-per-cpu=3800M \
  --time=00:10:00 --deadline=now+30minutes --chdir="$checkout" \
  --output="$build_log" "$batch_script" > "$job_id_file" &
waiter_pid=$!

status=0
wait "$waiter_pid" || status=$?
waiter_pid=''
if (( status != 0 )); then
  cancel_slurm_job
fi
if [[ -s $job_id_file ]]; then
  printf 'Slurm job %s finished with status %s\n' "$(< "$job_id_file")" "$status"
fi
if [[ -f $build_log ]]; then
  cat "$build_log"
fi
exit "$status"
