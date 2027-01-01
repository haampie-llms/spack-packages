# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCmaes(PythonPackage):
    """Lightweight Covariance Matrix Adaptation Evolution Strategy (CMA-ES) implementation."""

    homepage = "https://github.com/CyberAgentAILab/cmaes"
    pypi = "cmaes/cmaes-0.10.0.tar.gz"

    maintainers("eugeneswalker")

    license("MIT")

    version("0.13.1", sha256="5f56a9e8dd769ffd23ac2ad651979bdb6ca8846de60d97d03fe5ad8456c56c79")
    version("0.10.0", sha256="48afc70df027114739872b50489ae6b32461c307b92d084a63c7090a9742faf9")

    depends_on("python@3.9:", when="@0.13:", type=("build", "run"))

    depends_on("py-setuptools@77:", when="@0.13:", type="build")
    depends_on("py-setuptools@61:", type="build")

    depends_on("py-numpy", type=("build", "run"))
