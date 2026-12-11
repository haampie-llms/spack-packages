# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyUrlNormalize(PythonPackage):
    """URL normalization for Python."""

    homepage = "https://github.com/niksite/url-normalize"
    pypi = "url-normalize/url-normalize-1.4.3.tar.gz"

    license("MIT")

    version(
        "4.0.0",
        sha256="52ad9004d6278ea4b581f1cf2f4d016c4873bf3d81fd749b7472ac0206355d05",
        url="https://files.pythonhosted.org/packages/source/u/url-normalize/url_normalize-4.0.0.tar.gz",
    )
    version(
        "2.2.1",
        sha256="74a540a3b6eba1d95bdc610c24f2c0141639f3ba903501e61a52a8730247ff37",
        url="https://files.pythonhosted.org/packages/source/u/url-normalize/url_normalize-2.2.1.tar.gz",
    )
    version("1.4.3", sha256="d23d3a070ac52a67b83a1c59a0e68f8608d1cd538783b401bc9de2c0fac999b2")

    depends_on("python@3.6:3", type=("build", "run"))
    depends_on("python@3.8:", when="@2:", type=("build", "run"))
    depends_on("python@3.10:", when="@3:", type=("build", "run"))
    depends_on("python@3.11:", when="@3.1:", type=("build", "run"))
    depends_on("py-poetry@0.12:", when="@:1", type="build")
    depends_on("py-setuptools@42:", when="@2:", type="build")
    depends_on("py-setuptools@77:", when="@3:", type="build")
    depends_on("py-wheel", when="@2:", type="build")

    depends_on("py-six", when="@:1", type=("build", "run"))
    depends_on("py-idna@3.3:", when="@2:", type=("build", "run"))
    depends_on("py-idna@3.20:", when="@3.1:", type=("build", "run"))
