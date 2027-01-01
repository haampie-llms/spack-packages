# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPytestDatadir(PythonPackage):
    """Pytest plugin for manipulating test data directories and files."""

    homepage = "https://github.com/gabrielcnr/pytest-datadir"
    pypi = "pytest-datadir/pytest-datadir-1.4.1.tar.gz"
    maintainers("HaoZeke")

    license("MIT")

    version("1.9.0", sha256="1e81f37069571fe283b58d8c14386898b62e54543654b6b5335d74313c16b1af")
    version("1.4.1", sha256="9f7a3c4def6ac4cac3cc8181139ab53bd2667231052bd40cb07081748d4420f0")

    depends_on("python@3.11:", when="@1.9:", type=("build", "run"))
    depends_on("python@3.6:", type=("build", "run"))
    depends_on("py-setuptools@61:", when="@1.6:", type="build")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools-scm@6.2:+toml", when="@1.6:", type="build")
    depends_on("py-setuptools-scm", type="build")
    depends_on("py-pytest@7.0:", when="@1.6.1:", type=("build", "run"))
    depends_on("py-pytest@5.0:", type=("build", "run"))

    def url_for_version(self, version):
        name = "pytest_datadir" if version >= Version("1.6.0") else "pytest-datadir"
        return f"https://files.pythonhosted.org/packages/source/p/pytest-datadir/{name}-{version}.tar.gz"
