#!/bin/bash
# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

set -euo pipefail
export PATH=/usr/bin:/bin

printf 'Slurm job %s on %s, partition %s\n' \
  "${SLURM_JOB_ID:?}" "$(hostname -s)" "${SLURM_JOB_PARTITION:?}"
printf 'Allocation is %s cores and %s MiB per core\n' \
  "${SLURM_CPUS_PER_TASK:?}" "${SLURM_MEM_PER_CPU:?}"
if [[ $SLURM_JOB_PARTITION != cpu_test || $SLURM_CPUS_PER_TASK != 16 ||
      $SLURM_MEM_PER_CPU != 3800 ]]; then
  echo 'Unexpected Slurm allocation' >&2
  exit 1
fi

cpu_count=$(nproc)
grep '^Cpus_allowed_list:' /proc/self/status
if [[ $cpu_count != "$SLURM_CPUS_PER_TASK" ]]; then
  printf 'Process can use %s of %s requested cores\n' "$cpu_count" "$SLURM_CPUS_PER_TASK" >&2
  exit 1
fi

cgroup=$(awk -F: '$1 == "0" {print $3}' /proc/self/cgroup)
printf 'Process cgroup is %s\n' "$cgroup"
job_cgroup_prefix=${cgroup%%/job_"$SLURM_JOB_ID"/*}
if [[ $job_cgroup_prefix == "$cgroup" ]]; then
  printf 'Missing Slurm job cgroup in %s\n' "$cgroup" >&2
  exit 1
fi

memory_limit=$(<"/sys/fs/cgroup${job_cgroup_prefix}/job_${SLURM_JOB_ID}/memory.max")
expected_limit=$((SLURM_CPUS_PER_TASK * SLURM_MEM_PER_CPU * 1024 * 1024))
printf 'Job cgroup memory.max is %s bytes\n' "$memory_limit"
if [[ $memory_limit != "$expected_limit" ]]; then
  printf 'Expected a job memory limit of %s bytes\n' "$expected_limit" >&2
  exit 1
fi

build_dir=$(mktemp -d "$PWD/.slurm-smoke.XXXXXXXX")
trap 'rm -rf -- "$build_dir"' EXIT
cat >"$build_dir/smoke.c" <<'EOF'
#include <stdio.h>

int main(void)
{
    puts("Slurm smoke build ran successfully");
    return 0;
}
EOF
cc "$build_dir/smoke.c" -o "$build_dir/smoke"
"$build_dir/smoke"
