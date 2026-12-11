# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTypogrify(PythonPackage):
    """Filters for improving typography in HTML."""

    homepage = "https://github.com/justinmayer/typogrify"
    pypi = "typogrify/typogrify-2.1.0.tar.gz"

    license("BSD-3-Clause")

    version("2.1.0", sha256="f0aa004e98032a6e6be4c9da65e7eb7150e36ca3bf508adbcda82b4d003e61ee")

    depends_on("python@3.9:3", type=("build", "run"))
    depends_on("py-hatchling", type="build")
    depends_on("py-smartypants@1.8.3:", type=("build", "run"))
