# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPyCpuinfo2(PythonPackage):
    """Get CPU information from Python without a compiled extension."""

    homepage = "https://github.com/akx/py-cpuinfo2"
    pypi = "py-cpuinfo2/py_cpuinfo2-10.1.1.tar.gz"

    license("MIT")

    version("10.1.1", sha256="7861133863663f16e06eca63b12904ef100b5760415e92372dac0162799a4771")

    depends_on("python@3.9:", type=("build", "run"))
    depends_on("py-hatchling", type="build")
