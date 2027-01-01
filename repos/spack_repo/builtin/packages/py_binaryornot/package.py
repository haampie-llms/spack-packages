# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyBinaryornot(PythonPackage):
    """Ultra-lightweight pure Python package to check if a file is binary or text."""

    homepage = "https://binaryornot.readthedocs.io"
    url = "https://github.com/audreyr/binaryornot/archive/0.4.0.tar.gz"

    license("MIT", when="@0.5:")
    license("BSD-3-Clause", when="@:0.4")

    version("0.6.0", sha256="5ac33a5f2c27d1836f57aa8bd3a8a5410e4b43f861afcdda24dfcb48f13102f8")
    version("0.4.4", sha256="8cca04876a5e9d01f0dda79390e99089da87f3c1948ab2720661ba379d1b23f2")

    depends_on("python@3.10:", when="@0.6:", type=("build", "run"))
    depends_on("py-hatchling", when="@0.5:", type="build")

    # Historical dependencies
    depends_on("py-setuptools", when="@:0.4", type="build")
    depends_on("py-chardet", when="@:0.4")

    def url_for_version(self, version):
        prefix = "v" if version >= Version("0.5.0") else ""
        return f"https://github.com/audreyr/binaryornot/archive/{prefix}{version}.tar.gz"
