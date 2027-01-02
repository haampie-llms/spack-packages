# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyGenshi(PythonPackage):
    """Python toolkit for generation of output for the web"""

    pypi = "Genshi/Genshi-0.7.7.tar.gz"

    license("BSD-3-Clause")

    version("0.7.12", sha256="4bca21a5a2515dabf985176be897a5b3b624626b4a9fcb648720b7c5fab71627")
    version("0.7.7", sha256="c100520862cd69085d10ee1a87e91289e7f59f6b3d9bd622bf58b2804e6b9aab")

    depends_on("c", type="build")  # generated

    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools", type="run", when="@:0.7.10")
    depends_on("py-six", type=("build", "run", "test"), when="@:0.7.9")

    def url_for_version(self, version):
        name = "genshi" if version >= Version("0.7.10") else "Genshi"
        return f"https://files.pythonhosted.org/packages/source/G/Genshi/{name}-{version}.tar.gz"

    def test_testsuite(self):
        """run unittest suite"""
        python("-m", "unittest", "-v", "genshi.tests.suite")
