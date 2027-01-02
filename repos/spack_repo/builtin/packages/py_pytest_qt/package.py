# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPytestQt(PythonPackage):
    """A pytest plugin that allows programmers to write tests for
    PySide, PySide2 and PyQt applications."""

    homepage = "https://github.com/pytest-dev/pytest-qt"
    pypi = "pytest-qt/pytest-qt-3.3.0.tar.gz"

    license("MIT")

    version("4.5.0", sha256="51620e01c488f065d2036425cbc1cbcf8a6972295105fd285321eb47e66a319f")
    version("3.3.0", sha256="714b0bf86c5313413f2d300ac613515db3a1aef595051ab8ba2ffe619dbe8925")

    depends_on("python@3.9:", when="@4.5:", type=("build", "run"))
    depends_on("python@2.7:2.8,3.4:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools-scm", type="build")
    depends_on("py-pytest@3:", type=("build", "run"))
    depends_on("py-pluggy@1.1:", when="@4.4:", type=("build", "run"))
    depends_on("py-typing-extensions", when="@4.5:", type=("build", "run"))

    def url_for_version(self, version):
        name = "pytest_qt" if version >= Version("4.5.0") else "pytest-qt"
        return (
            f"https://files.pythonhosted.org/packages/source/p/pytest-qt/{name}-{version}.tar.gz"
        )
