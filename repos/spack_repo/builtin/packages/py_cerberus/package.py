# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCerberus(PythonPackage):
    """Lightweight, extensible schema and data validation
    tool for Python dictionaries"""

    homepage = "http://docs.python-cerberus.org/"
    pypi = "Cerberus/Cerberus-1.3.4.tar.gz"

    license("0BSD")

    version("1.3.8", sha256="579554887ffd189226774b87570f4a76db75cf0efcbaffcacd5e98b8ee877f61")
    version("1.3.4", sha256="d1b21b3954b2498d9a79edf16b3170a3ac1021df88d197dc2ce5928ba519237c")

    depends_on("python@3.7:", when="@1.3.6:", type=("build", "run"))
    depends_on("python@2.7:", type=("build", "run"))
    depends_on("py-setuptools", type="build")

    def url_for_version(self, version):
        name = "cerberus" if version >= Version("1.3.6") else "Cerberus"
        return f"https://files.pythonhosted.org/packages/source/C/Cerberus/{name}-{version}.tar.gz"
