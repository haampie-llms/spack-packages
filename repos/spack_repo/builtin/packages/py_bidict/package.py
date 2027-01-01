# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyBidict(PythonPackage):
    """The bidirectional mapping library for Python."""

    homepage = "https://github.com/jab/bidict"
    pypi = "bidict/bidict-0.23.1.tar.gz"

    license("MPL-2.0")

    version("0.24.1", sha256="4dca6c17f0b01700e9f24359daa5ebabf7be022d99f4cb2a257b6af2a5076c88")
    version("0.23.1", sha256="03069d763bc387bbd20e7d49914e75fc4132a41937fa3405417e1a5a2d006d71")

    depends_on("python@3.11:", when="@0.24:", type=("build", "run"))
    depends_on("python@3.8:", type=("build", "run"))
    depends_on("py-typing-extensions@4:", when="@0.24: ^python@:3.11", type=("build", "run"))
    depends_on("py-uv-build@0.8.13:0.11", when="@0.24.1:", type="build")

    # Historical dependencies
    depends_on("py-setuptools@40.9:", when="@:0.23", type="build")
