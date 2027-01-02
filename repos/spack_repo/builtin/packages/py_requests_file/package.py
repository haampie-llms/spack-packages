# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyRequestsFile(PythonPackage):
    """File transport adapter for Requests."""

    homepage = "https://github.com/dashea/requests-file"
    pypi = "requests-file/requests-file-1.5.1.tar.gz"

    maintainers("LydDeb")

    license("Apache-2.0")

    version("3.0.1", sha256="f14243d7796c588f3521bd423c5dea2ee4cc730e54a3cac9574d78aca1272576")
    version("1.5.1", sha256="07d74208d3389d01c38ab89ef403af0cfec63957d53a0081d8eca738d0247d8e")

    depends_on("py-setuptools@61.2:", when="@2:", type="build")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools-scm@3.4.3:+toml", when="@2:", type="build")
    depends_on("py-requests@1.0.0:", type=("build", "run"))
    depends_on("py-six", when="@:1", type=("build", "run"))

    def url_for_version(self, version):
        name = "requests_file" if version >= Version("2.1.0") else "requests-file"
        return f"https://files.pythonhosted.org/packages/source/r/requests-file/{name}-{version}.tar.gz"
