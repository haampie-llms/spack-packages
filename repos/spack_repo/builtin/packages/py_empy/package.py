# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyEmpy(PythonPackage):
    """A powerful and robust templating system for Python"""

    homepage = "http://www.alcyone.com/software/empy"
    pypi = "empy/empy-3.3.4.tar.gz"

    license("BSD-3-Clause", when="@4:")
    license("Ruby", when="@:3")

    version("4.2.1", sha256="b831d642fca95507820b53774c051803142b8441b8c42bf800011da06ba4241b")
    version("3.3.4", sha256="73ac49785b601479df4ea18a7c79bc1304a8a7c34c02b9472cf1206ae88f01b3")

    # pip silently replaces distutils with setuptools
    depends_on("py-setuptools", type="build")
