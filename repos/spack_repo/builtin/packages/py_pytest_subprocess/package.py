# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPytestSubprocess(PythonPackage):
    """A plugin to fake subprocess for pytest."""

    homepage = "https://pytest-subprocess.readthedocs.io/en/latest/"
    pypi = "pytest-subprocess/pytest-subprocess-1.5.0.tar.gz"
    git = "https://github.com/aklajnert/pytest-subprocess"

    maintainers("wdconinc")

    license("MIT")

    version("1.6.0", sha256="b2d746eb1b768a6f9087e5c7c91f87fb9d40c7fdc777550dc00397af428a0654")
    version("1.5.0", sha256="d7693b96f588f39b84c7b2b5c04287459246dfae6be1dd4098937a728ad4fbe3")

    depends_on("py-setuptools", type="build")
    depends_on("py-pytest@4:", type=("build", "run"))

    def url_for_version(self, version):
        name = "pytest_subprocess" if version >= Version("1.5.1") else "pytest-subprocess"
        return f"https://files.pythonhosted.org/packages/source/p/pytest-subprocess/{name}-{version}.tar.gz"
