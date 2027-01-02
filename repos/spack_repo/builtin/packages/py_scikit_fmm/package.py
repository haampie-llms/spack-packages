# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyScikitFmm(PythonPackage):
    """scikit-fmm is a Python extension module which implements the fast marching
    method."""

    pypi = "scikit-fmm/scikit_fmm-2025.6.23.tar.gz"
    git = "https://github.com/scikit-fmm/scikit-fmm.git"

    maintainers("archxlith")

    license("BSD-3-Clause")

    version("master", branch="master")
    version("2025.6.23", sha256="a3208f5f3881e40b7878d1121ba39b8d57f1bc38fb4e5f0d9d1c66a9b007e44f")
    version("2019.1.30", sha256="eb64b6d8e30b8df8f8636d5fc4fd7ca6a9b05938ccd62518c80c1d9e823069dd")

    depends_on("cxx", type="build")  # generated

    depends_on("py-numpy@1.0.2:", type=("build", "run"))
    depends_on("py-setuptools", type="build", when="@:2023")
    depends_on("py-meson-python", type="build", when="@2024:")

    depends_on("python@3.10:", type=("build", "run"), when="@2025.6.23:")
    # uses numpy.distutils
    depends_on("python@:3.11", type=("build", "run"), when="@:2023")

    def url_for_version(self, version):
        sep = "_" if version >= Version("2024") else "-"
        return (
            "https://files.pythonhosted.org/packages/source/s/scikit-fmm/"
            f"scikit{sep}fmm-{version}.tar.gz"
        )
