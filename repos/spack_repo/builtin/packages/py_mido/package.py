# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyMido(PythonPackage):
    """Mido is a library for working with MIDI messages and ports. It's
    designed to be as straight forward and Pythonic as possible."""

    homepage = "https://mido.readthedocs.io/"
    url = "https://github.com/mido/mido/archive/1.2.9.tar.gz"

    license("MIT")

    version("1.3.3", sha256="ca8c0bb96c82737e9c2a776162c3223c258838324b3bea933b90b6fc7222a088")
    version("1.2.9", sha256="6d68d7514bb3320f505ba4d7e06006c4725c0b97f281126bc983f3f7eeed697a")
    version("1.2.8", sha256="4d26706430ea87dfcd950b19979d3edb97b2b113eb7e233c64290713cf7ec7b9")
    version("1.2.7", sha256="7fb8d2c4b16b1d4f18b2e440654905ad63a8d24121f41b0126f39e3c7db89cf1")
    version("1.2.6", sha256="870d2f470ce1123324f9ef9676b6c9f2580293dd2a07fdfe00e20a47740e8b8e")

    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@61:", when="@1.3:", type="build")
    depends_on("py-setuptools-scm", when="@1.3:", type="build")
    depends_on("python@3.7:3", when="@1.3:", type=("build", "run"))
    depends_on("py-packaging", when="@1.3:", type=("build", "run"))

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        if self.spec.satisfies("@1.3:"):
            env.set("SETUPTOOLS_SCM_PRETEND_VERSION", str(self.version))
