# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPyxattr(PythonPackage):
    """Python interface to filesystem extended attributes."""

    homepage = "https://pyxattr.k1024.org/"
    pypi = "pyxattr/pyxattr-0.9.0.tar.gz"

    license("LGPL-2.1-or-later")

    version("0.9.0", sha256="9e459f91268bc97daa6ccd49f3f96cfd1189e52d072cca66cb685c6bdf3d7516")
    version("0.8.2", sha256="72f0c85b506ba76b0169acb9dd7ea979b3e4f92744e75688ad87163c316c3ffd")

    depends_on("c", type="build")
    depends_on("python@3.7:", type=("build", "run"), when="@:0.8")
    depends_on("python@3.9:", type=("build", "run"), when="@0.9:")
    depends_on("py-setuptools", type="build", when="@:0.8")
    depends_on("py-setuptools@77:", type="build", when="@0.9:")
