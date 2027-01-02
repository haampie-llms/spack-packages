# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyQsymm(PythonPackage):
    """Qsymm is a symmetry finder and symmetric Hamiltonian generator.
    It automatically generates model Hamiltonians from symmetry
    constraints and finds the full symmetry group of your Hamiltonian."""

    homepage = "https://gitlab.kwant-project.org/qt/qsymm"
    pypi = "qsymm/qsymm-1.2.7.tar.gz"
    git = "https://gitlab.kwant-project.org/qt/qsymm.git"

    # Add a list of GitHub accounts to notify when the
    # package is updated
    maintainers("payerle")

    license("BSD-2-Clause")

    version("1.4.0", sha256="3920e49207f597cb41706b97a15e832c342ebbbfc3d0e20207cd7318ad205221")
    version("1.2.7", sha256="9af92a30c3f72883c744d4717e4ec30c8b48121e208c10553e8e0e428fe43bbc")

    depends_on("py-pytest-runner", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.7:", when="@1.4:")
        depends_on("python@3.5:")
        depends_on("py-setuptools")
        depends_on("py-numpy@1.16.2:", when="@1.4:")
        depends_on("py-numpy@1.13:")
        depends_on("py-scipy@1.1:", when="@1.4:")
        depends_on("py-scipy@0.19:")
        depends_on("py-sympy@1.3:", when="@1.4:")
        depends_on("py-sympy@1.1:")
        depends_on("py-tinyarray@1.2.2:", when="@1.4:")
        depends_on("py-tinyarray")

        # Historical dependencies
        # pkg_resources
        depends_on("py-setuptools@:81", when="@:1.2")
        depends_on("py-sympy@:1.11", when="@:1.2")
