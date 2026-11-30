# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTorchEinopsUtils(PythonPackage):
    """Tensor rearrangement utilities for PyTorch and einops."""

    homepage = "https://github.com/lucidrains/torch-einops-utils"
    pypi = "torch_einops_utils/torch_einops_utils-0.2.10.tar.gz"

    license("MIT")

    version("0.2.10", sha256="088cb6c436babc7d1a31f849cb4d0bf98369b09c4d80ba21be2d38485cfa4ebc")

    depends_on("py-hatchling", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.9:")
        depends_on("py-einops@0.8.1:")
        depends_on("py-torch@2.5:")
