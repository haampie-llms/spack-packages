# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyApptools(PythonPackage):
    """The apptools project includes a set of packages that Enthought has found
    useful in creating a number of applications. They implement functionality
    that is commonly needed by many applications."""

    homepage = "https://docs.enthought.com/apptools"
    pypi = "apptools/apptools-4.5.0.tar.gz"

    license("BSD-3-Clause")

    version("5.3.1", sha256="7dd8f3a95ca02fc1c03f82cebbe6bed0f74e74fb93e4f66987fa4d8e606ff167")
    version("4.5.0", sha256="260ae0e2a86cb2df2fede631ab6ac8ece694a58a1def78cd015c890c57140582")

    depends_on("py-setuptools", type="build")
    depends_on("python@3.8:", when="@5.3:", type=("build", "run"))
    depends_on("python@3.6:", when="@5:", type=("build", "run"))
    depends_on("py-traits@6.2:", when="@5.2:", type=("build", "run"))

    # Historical dependencies
    depends_on("py-configobj", when="@:5.2", type=("build", "run"))
    depends_on("py-six", when="@:4", type=("build", "run"))
    depends_on("py-traitsui", when="@:5.2", type=("build", "run"))
