# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyBotorch(PythonPackage):
    """BoTorch is a library for Bayesian Optimization built on PyTorch."""

    homepage = "https://botorch.org/"
    pypi = "botorch/botorch-0.6.4.tar.gz"

    maintainers("adamjstewart", "meyersbs")

    license("MIT")

    version("0.18.1", sha256="f3e444efae2622b3ad88a5efe1859583ba2cd0913761f76677a189b2fd1aee99")
    version("0.8.4", sha256="e2c17efa8fcda3c9353bbd14ba283ddf237d66151097c0af483bbaaaac61288b")
    version("0.8.3", sha256="e529f7adbb2b54f46125ae904682fc0f0d02ab8bdb9067ede521c379b355bf73")

    with default_args(type="build"):
        depends_on("py-setuptools")
        depends_on("py-setuptools@77:", when="@0.17:")
        depends_on("py-setuptools-scm+toml", when="@0.8.3:")

    with default_args(type=("build", "run")):
        depends_on("python@3.11:", when="@0.17:")
        depends_on("py-torch@2.4:", when="@0.18:")
        depends_on("py-torch@2.2:", when="@0.17:")
        depends_on("py-torch@1.12:", when="@0.8.3:")
        depends_on("py-gpytorch@1.15.2:", when="@0.17.1:")
        depends_on("py-gpytorch@1.10:", when="@0.8.4:")
        depends_on("py-gpytorch@1.9.1:", when="@0.8.3:")
        depends_on("py-scipy")
        depends_on("py-multipledispatch")
        depends_on("py-pyro-ppl@1.8.4:", when="@0.8.3:0.17")
        depends_on("py-typing-extensions", when="@0.12:")
        depends_on("py-pyre-extensions", when="@0.13:")
        depends_on("py-threadpoolctl", when="@0.13:")
        depends_on("py-linear-operator@0.6.1:", when="@0.17.1:")
        depends_on("py-linear-operator@0.4.0:", when="@0.8.4:")
        depends_on("py-linear-operator@0.3.0:", when="@0.8.3:")

    depends_on("ninja", when="@0.18:", type="run")

    @when("@:0.15")
    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        env.set("ALLOW_LATEST_GPYTORCH_LINOP", "True")
