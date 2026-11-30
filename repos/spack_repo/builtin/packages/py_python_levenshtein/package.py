# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPythonLevenshtein(PythonPackage):
    """Python extension for computing string edit distances and
    similarities."""

    homepage = "https://github.com/ztane/python-Levenshtein"
    pypi = "python-Levenshtein/python-Levenshtein-0.12.0.tar.gz"

    license("GPL-2.0-or-later")

    version(
        "0.27.5",
        sha256="b01ad92a8e775bae997b60758fb7acc65c8bbd3f77892190616ddc86073c10bd",
        url="https://files.pythonhosted.org/packages/source/p/python-levenshtein/python_levenshtein-0.27.5.tar.gz",
    )
    version("0.12.0", sha256="033a11de5e3d19ea25c9302d11224e1a1898fe5abd23c61c7c360c25195e3eb1")

    depends_on("c", when="@:0.12", type="build")  # generated
    depends_on("python@3.10:", when="@0.27.5:", type=("build", "run"))
    depends_on("py-levenshtein@=0.27.5", when="@=0.27.5", type=("build", "run"))

    depends_on("py-setuptools", type="build")
