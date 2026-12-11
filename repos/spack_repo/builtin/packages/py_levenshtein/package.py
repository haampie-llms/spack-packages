# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyLevenshtein(PythonPackage):
    """Native Python extension for string edit distances and similarities."""

    homepage = "https://github.com/rapidfuzz/Levenshtein"
    pypi = "levenshtein/levenshtein-0.27.5.tar.gz"

    license("GPL-2.0-or-later")

    version("0.27.6", sha256="3de67a36401021ecb959333b98d5661b049cf85db31ca629898e3469af21da4a")
    version("0.27.5", sha256="22021caf5867a46fae5ab927bbdcb430599d7e5ee3898449cbbe430ff07b7d08")

    depends_on("python@3.11:", type=("build", "run"))
    depends_on("py-rapidfuzz@3.9:3", type=("build", "run"))

    with default_args(type="build"):
        depends_on("c")
        depends_on("cxx")
        depends_on("cmake@3.15:")
        depends_on("ninja")
        depends_on("py-scikit-build-core@0.11:")

    def config_settings(self, spec, prefix):
        # Use the release's copy of RapidFuzz C++ headers.
        return {"cmake.define.CMAKE_DISABLE_FIND_PACKAGE_rapidfuzz": "ON"}
