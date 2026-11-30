# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTempora(PythonPackage):
    """Objects and routines pertaining to date and time (tempora)"""

    homepage = "https://github.com/jaraco/tempora"
    pypi = "tempora/tempora-1.14.1.tar.gz"

    license("MIT")

    version("5.13.0", sha256="1e6fe03d8c9ccec557e58f18bf3743e6c1a7b09b32bcda07b73be233ef5b24c1")
    version("1.14.1", sha256="cb60b1d2b1664104e307f8e5269d7f4acdb077c82e35cd57246ae14a3427d2d6")

    with default_args(type="build"):
        depends_on("py-setuptools@34.4:", when="@:5.9")
        depends_on("py-setuptools@42:", when="@4:5.9")
        depends_on("py-setuptools@56:", when="@4.1.2:5.9")
        depends_on("py-setuptools@61.2:", when="@5.6:5.9")
        depends_on("py-setuptools@77:", when="@5.8.1:5.9")
        depends_on("py-setuptools-scm@1.15.0:", when="@:3")
        depends_on("py-setuptools-scm@3.4.1:+toml", when="@4:5.9")
        depends_on("py-wheel", when="@:4")
        depends_on("py-coherent-licensed", when="@5.8.1:5.9")
        depends_on("py-flit-core@3.11:3", when="@5.10:")

    with default_args(type=("build", "run")):
        depends_on("python@2.7:")
        depends_on("python@3.6:", when="@2:")
        depends_on("python@3.7:", when="@5:")
        depends_on("python@3.8:", when="@5.4:")
        depends_on("python@3.9:", when="@5.8:")
        depends_on("python@3.10:", when="@5.9:")
        depends_on("py-six", when="@:1")
        depends_on("py-pytz", when="@:5.5")
        depends_on("py-python-dateutil", when="@5.7:")
        depends_on("py-jaraco-functools@1.20:", when="@:5.1,5.2.1:5.8")
        depends_on("py-jaraco-functools@4.2:", when="@5.9")
        depends_on("py-jaraco-functools", when="@5.10:")
        depends_on("py-jaraco-collections@5.2.1:", when="@5.9")
        depends_on("py-jaraco-collections", when="@5.10:")
        depends_on("py-jaraco-context", when="@5.9:")
        depends_on("py-more-itertools", when="@5.9")
        depends_on("py-typing-extensions", when="@5.10:")
