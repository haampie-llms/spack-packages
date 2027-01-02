# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyDebtcollector(PythonPackage):
    """
    A collection of Python deprecation patterns and strategies that help you
    collect your technical debt in a non-destructive manner.
    """

    homepage = "https://docs.openstack.org/debtcollector/latest"
    pypi = "debtcollector/debtcollector-2.2.0.tar.gz"

    maintainers("haampie")

    version("3.2.0", sha256="8e90c35119009c35e94f0c5b101f61d1eb91c614655ce4dd5b9c6f50bb8f090f")
    version("2.2.0", sha256="787981f4d235841bf6eb0467e23057fb1ac7ee24047c32028a8498b9128b6829")

    depends_on("python@3.6:", type=("build", "run"))
    depends_on("python@3.11:", type=("build", "run"), when="@3.2:")
    depends_on("py-setuptools", type="build")
    depends_on("py-pbr@2.0.0:2.0,2.1.1:", type="build")
    depends_on("py-pbr@6.1.1:", type="build", when="@3.1:")

    depends_on("py-six@1.10.0:", type=("build", "run"), when="@:2.3")
    depends_on("py-wrapt@1.7.0:", type=("build", "run"))
    depends_on("py-wrapt@2.1:", type=("build", "run"), when="@3.1:")
