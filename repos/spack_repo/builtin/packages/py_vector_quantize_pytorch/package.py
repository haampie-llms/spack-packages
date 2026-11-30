# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyVectorQuantizePytorch(PythonPackage):
    """A vector quantization library originally transcribed
    from Deepmind's tensorflow implementation, made
    conveniently into a package. It uses exponential moving
    averages to update the dictionary."""

    homepage = "https://github.com/lucidrains/vector-quantize-pytorch"
    pypi = "vector_quantize_pytorch/vector_quantize_pytorch-0.3.9.tar.gz"

    license("MIT")

    version("1.34.1", sha256="940ec5220bdcffec0f52a5184f120a63930ce15476b6e6137bb2cb96c098d18f")
    version("0.3.9", sha256="783ca76251299f0e3eb244062bc05c4416bb29157e57077e4a8969c5277f05ee")

    depends_on("py-setuptools", when="@:0.3.9", type="build")
    depends_on("py-hatchling", when="@1.34.1:", type="build")

    with default_args(type=("build", "run")):
        depends_on("py-einops")
        depends_on("py-torch")

    with when("@1.34.1:"):
        with default_args(type=("build", "run")):
            depends_on("python@3.9:")
            depends_on("py-einops@0.8:")
            depends_on("py-einx@0.3:")
            depends_on("py-loguru")
            depends_on("py-torch@2.4:")
            depends_on("py-torch-einops-utils@0.1.42:")
