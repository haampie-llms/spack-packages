# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyBeancount(PythonPackage):
    """A double-entry bookkeeping computer language that lets you define
    financial transaction records in a text file, read them in memory,
    generate a variety of reports from them, and provides a web
    interface.."""

    homepage = "http://furius.ca/beancount/"
    pypi = "beancount/beancount-2.3.3.tar.gz"

    license("GPL-2.0-only")

    version("3.2.3", sha256="f52c4d237bcb092cbf02a29373d3e59d95349c2828a91491818ae437ee220f74")
    version("2.3.3", sha256="d9a29839ea867d1dda7af1f4bf5d3959aa7c1574cd4a0bc86f69ee64c555c71c")

    depends_on("c", type="build")  # generated

    depends_on("python@3.9:", when="@3.1:", type=("build", "run"))
    depends_on("python@3.6:", type=("build", "run"))
    depends_on("py-python-dateutil@2.6:", when="@3:", type=("build", "run"))
    depends_on("py-python-dateutil", type=("build", "run"))

    with when("@3:"):
        depends_on("py-meson-python@0.14:", type="build")
        depends_on("meson@1.2.1:", type="build")
        depends_on("bison@3.8:", when="@3.1:", type="build")
        depends_on("flex@2.6.4:", when="@3.1:", type="build")
        depends_on("py-click@7:", type=("build", "run"))
        depends_on("py-regex@2022.9.13:", type=("build", "run"))

    with when("@:2"):
        depends_on("py-setuptools", type=("build"))
        depends_on("py-bottle", type=("build", "run"))
        depends_on("py-lxml+htmlsoup", type=("build", "run"))
        depends_on("py-ply", type=("build", "run"))
        depends_on("py-python-magic", type=("build", "run"))
        depends_on("py-beautifulsoup4", type=("build", "run"))
        depends_on("py-requests", type=("build", "run"))
        depends_on("py-chardet", type=("build", "run"))
        depends_on("py-google-api-python-client", type=("build", "run"))
