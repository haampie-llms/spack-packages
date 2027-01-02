# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPytestFlake8(PythonPackage):
    """pytest plugin to check FLAKE8 requirements."""

    homepage = "https://github.com/tholo/pytest-flake8"
    pypi = "pytest-flake8/pytest-flake8-0.8.1.tar.gz"

    license("MIT", when="@1.2:")
    license("BSD-2-Clause", when="@:1.1")

    version("1.3.0", sha256="88fb35562ce32d915c6ba41ef0d5e1cfcdd8ff884a32b7d46aa99fc77a3d1fe6")
    version("0.8.1", sha256="aa10a6db147485d71dad391d4149388904c3072194d51755f64784ff128845fd")

    depends_on("python@3.9:", when="@1.3:", type=("build", "run"))
    depends_on("py-setuptools@61.2:", when="@1.2:", type="build")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools-scm@3.4.1:+toml", when="@1.2:", type="build")
    depends_on("py-setuptools-scm", when="@1.1.2:", type="build")

    # Install requires:
    depends_on("py-flake8@4.0:", when="@1.1.1:", type=("build", "run"))
    depends_on("py-flake8@3.0:", type=("build", "run"))
    depends_on("py-pytest@7.0:", when="@1.1.1:", type=("build", "run"))
    depends_on("py-pytest@2.8:", type=("build", "run"))

    def url_for_version(self, version):
        name = "pytest_flake8" if version >= Version("1.1.2") else "pytest-flake8"
        return f"https://files.pythonhosted.org/packages/source/p/pytest-flake8/{name}-{version}.tar.gz"
