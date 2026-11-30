# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PySelenium(PythonPackage):
    """Python language bindings for Selenium WebDriver.

    The selenium package is used to automate web browser interaction from
    Python."""

    homepage = "https://github.com/SeleniumHQ/selenium/"
    pypi = "selenium/selenium-3.141.0.tar.gz"

    license("Apache-2.0")

    version("4.54.0", sha256="ed5ad5a8c77372ac824ed736ac627d02f41c5bf38be33467f15aaf5a4e038888")
    version("3.141.0", sha256="deaf32b60ad91a4611b98d8002757f29e6f2c2d5fcaf202e1c9ad06d6772300d")

    depends_on("py-setuptools", type="build")
    depends_on("py-urllib3", type=("build", "run"))

    with when("@4.54:"):
        depends_on("c", type="build")
        depends_on("py-setuptools@77:", type="build")
        depends_on("py-setuptools-rust@1.7:", type="build")
        depends_on("rust@1.93:", type="build")

        with default_args(type=("build", "run")):
            depends_on("python@3.10:")
            depends_on("py-certifi@2026.10.23:")
            depends_on("py-trio@0.31:0")
            depends_on("py-trio-websocket@0.12.2:0")
            depends_on("py-typing-extensions@4.15:4")
            depends_on("py-urllib3@2.6.3:2+socks")
            depends_on("py-websocket-client@1.8:1")
