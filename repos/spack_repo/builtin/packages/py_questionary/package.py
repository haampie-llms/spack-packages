# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyQuestionary(PythonPackage):
    """Questionary is a Python library for effortlessly building
    pretty command line interfaces.
    """

    homepage = "https://github.com/tmbo/questionary"
    pypi = "questionary/questionary-1.9.0.tar.gz"

    maintainers("mathomp4")

    license("MIT")

    version("2.1.1", sha256="3d7e980292bb0107abaa79c68dd3eee3c561b83a0f89ae482860b181c8bd412d")
    version("2.1.0", sha256="6302cdd645b19667d8f6e6634774e9538bfcd1aad9be287e743d96cacaf95587")
    version("1.9.0", sha256="a050fdbb81406cddca679a6f492c6272da90cb09988963817828f697cf091c55")

    depends_on("python@3.9:", type=("build", "run"), when="@2.1.1:")
    depends_on("python@3.8:", type=("build", "run"), when="@2.1.0")
    depends_on("python@3.6:3.9", type=("build", "run"), when="@1.9.0")

    # 2.x declares poetry-core as its backend; only 1.x used full poetry, which pulls in
    # py-keyring, py-cryptography and a Rust toolchain for a pure-Python build.
    depends_on("py-poetry@1.0.5:", type="build", when="@:1")
    depends_on("py-poetry-core", type="build", when="@2:")
    depends_on("py-prompt-toolkit@2.0:3", type=("build", "run"))
