# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPytestIsort(PythonPackage):
    """py.test plugin to check import ordering using isort"""

    homepage = "https://github.com/moccu/pytest-isort/"
    pypi = "pytest-isort/pytest-isort-0.3.1.tar.gz"

    license("MIT")

    version("4.0.0", sha256="00e99642e282b00b849cf9b49d9102a02ab8c4ec549ace57d7868b723713aaa9")
    version("0.3.1", sha256="4bfee60dad1870b51700d55a85f5ceda766bd9d3d2878c1bbabee80e61b1be1a")

    depends_on("python@3.8:3", when="@4:", type=("build", "run"))
    depends_on("py-poetry-core@1:", when="@3.1:", type="build")
    depends_on("py-setuptools", when="@:2", type="build")
    depends_on("py-pytest@5.0:", when="@3:", type=("build", "run"))
    depends_on("py-pytest@3.5:", type=("build", "run"))
    depends_on("py-isort@4.0:", type=("build", "run"))

    def url_for_version(self, version):
        name = "pytest_isort" if version >= Version("3.1.0") else "pytest-isort"
        return f"https://files.pythonhosted.org/packages/source/p/pytest-isort/{name}-{version}.tar.gz"
