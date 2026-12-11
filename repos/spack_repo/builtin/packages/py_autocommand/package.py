# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAutocommand(PythonPackage):
    """Create a command-line program from a Python function."""

    homepage = "https://github.com/Lucretiel/autocommand"
    pypi = "autocommand/autocommand-2.2.2.tar.gz"

    license("LGPL-3.0-only")

    version("2.2.2", sha256="878de9423c5596491167225c2a455043c3130fb5b7286ac83443d45e74955f34")

    depends_on("python@3.7:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
