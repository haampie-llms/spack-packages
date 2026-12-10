# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyBackportsZstd(PythonPackage):
    """Backport of Python's compression.zstd module."""

    homepage = "https://github.com/rogdham/backports.zstd"
    pypi = "backports_zstd/backports_zstd-1.8.1.tar.gz"

    license("PSF-2.0")

    version("1.8.1", sha256="c8929bf0ce07c020bc330442fae266c8ef112cae269f85457e8cf857cab57200")

    depends_on("c", type="build")
    depends_on("py-setuptools@80:", type="build")
    depends_on("python@3.10:3.13", type=("build", "run"))
    depends_on("zstd@1.6.0: libs=shared")

    def config_settings(self, spec, prefix):
        return {"--build-option": "--system-zstd"}
