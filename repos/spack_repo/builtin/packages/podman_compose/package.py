# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PodmanCompose(PythonPackage):
    """A container composition tool for Podman"""

    homepage = "https://podman.io"
    url = "https://github.com/containers/podman-compose/archive/refs/tags/v1.4.0.tar.gz"
    maintainers("scothalverson")
    license("GPL-2.0-only")
    version("1.6.0", sha256="dffdec88deb6da8437a86d82340e213c3a616933807fe3fd5978f0c8c325e5e2")
    version("1.4.0", sha256="167860361357f32e09660342756442ac6f9adf182f00ade1309b550de48ed494")
    depends_on("podman", type="run")
    depends_on("python@3.9:", type=("build", "run"), when="@1.5:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77:", type="build", when="@1.5:")
    depends_on("py-pyyaml", type=("build", "run"))
    depends_on("py-python-dotenv", type=("build", "run"))
