# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyJaracoText(PythonPackage):
    """Utilities for processing strings and text files."""

    homepage = "https://github.com/jaraco/jaraco.text"
    pypi = "jaraco_text/jaraco_text-4.1.0.tar.gz"

    license("MIT")

    version("4.3.0", sha256="ddd5eb6259d0701e08cb642c8d6b63bcc73947d03df9239ea67bbef911b3e4e1")
    version("4.1.0", sha256="d69b22dec062a6fcbcffef67205cbd20258c48df2d417b35185fa0fd8dd860ff")

    with default_args(type="build"):
        depends_on("py-setuptools@77:")
        depends_on("py-setuptools-scm@3.4.1:+toml")
        depends_on("py-coherent-licensed")

    with default_args(type=("build", "run")):
        depends_on("python@3.9:")
        depends_on("python@3.10:", when="@4.3:")
        depends_on("py-autocommand", when="@:4.1")
        depends_on("py-typer-slim", when="@4.2:")
        depends_on("py-jaraco-context@4.1:")
        depends_on("py-jaraco-functools")
        depends_on("py-more-itertools")
