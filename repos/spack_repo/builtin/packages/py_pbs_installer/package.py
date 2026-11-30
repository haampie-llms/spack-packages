# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPbsInstaller(PythonPackage):
    """Find and install Python Standalone Builds."""

    homepage = "https://github.com/frostming/pbs-installer"
    pypi = "pbs_installer/pbs_installer-2026.11.24.tar.gz"

    license("MIT")

    version(
        "2026.12.1",
        sha256="501faf7a4bfc7bdbe535fa8090e355eca8bc884cd457021b863645c62fa2dbd4",
    )
    version(
        "2026.11.24",
        sha256="810e252b45a0e3dc295953f1257d9793a1edcb7a920aaca89c24c6d750a22b77",
    )
    version(
        "2026.10.21",
        sha256="265c46b81ecc7ffddcc4607be0b87c0797c91911e1492325a563428f569a20c5",
    )

    variant("download", default=False, description="Download Python distribution archives")
    variant("install", default=False, description="Extract Python distribution archives")

    depends_on("py-pdm-backend", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.9:")
        depends_on("python@3.10:", when="@2026.10.25:")
        depends_on("py-httpx2@2.14:2", when="@2026.10.25:+download")
        depends_on("py-httpx@0.27:0", when="@:2026.10.24+download")
        depends_on("py-backports-zstd@1:", when="+install ^python@:3.13")
