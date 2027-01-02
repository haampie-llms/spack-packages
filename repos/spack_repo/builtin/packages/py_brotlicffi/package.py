# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyBrotlicffi(PythonPackage):
    """Python CFFI bindings to the Brotli library."""

    homepage = "https://github.com/python-hyper/brotlicffi"
    pypi = "brotlicffi/brotlicffi-1.2.1.0.tar.gz"

    license("MIT")

    version("1.2.1.0", sha256="5d0b89e959f643aab4c58c15c06e1e87b6f6605e5e88c3c1c28f5ce1c58c4e5f")

    depends_on("c", type="build")

    depends_on("brotli@1.2:")
    depends_on("py-setuptools", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.8:")
        depends_on("py-cffi@1.17:", when="^python@3.13:")
        depends_on("py-cffi@1:")

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        env.set("USE_SHARED_BROTLI", "1")
