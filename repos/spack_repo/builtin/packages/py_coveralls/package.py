# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCoveralls(PythonPackage):
    """coveralls.io is a service for publishing your coverage stats online."""

    homepage = "https://coveralls-python.readthedocs.io/en/latest/index.html"
    pypi = "coveralls/coveralls-3.0.1.tar.gz"

    maintainers("dorton21")

    license("MIT")

    version("4.1.0", sha256="dab364025ba80cbb95ce56c6fc62cd9172d7fd637060ea235dde99d9b46a4494")
    version("3.0.1", sha256="cbb942ae5ef3d2b55388cb5b43e93a269544911535f1e750e1c656aef019ce60")

    variant("pyyaml", default=False, description="Enable useage of pyyaml")

    depends_on("python@3.5:", type=("build", "run"))
    depends_on("python@3.10:", type=("build", "run"), when="@4.0.2:")
    depends_on("py-setuptools", type="build", when="@:3")
    depends_on("py-poetry-core@1:", type="build", when="@4:")
    depends_on("py-pyyaml@3.10:", type=("build", "run"), when="+pyyaml")
    depends_on("py-coverage@4.1:5", type=("build", "run"), when="@:3.2")
    depends_on("py-coverage@5:5,6.1.2:7+toml", type=("build", "run"), when="@4.0.1:")
    depends_on("py-docopt@0.6.1:", type=("build", "run"), when="@:4.0")
    depends_on("py-requests@1:", type=("build", "run"))
    depends_on("py-requests@:2", type=("build", "run"), when="@4:")
    depends_on("py-typer@0.12:0", type=("build", "run"), when="@4.1:")
