# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTorchGeometric(PythonPackage):
    """Graph Neural Network Library for PyTorch."""

    homepage = "https://pyg.org/"
    pypi = "torch-geometric/torch_geometric-2.5.3.tar.gz"
    git = "https://github.com/pyg-team/pytorch_geometric.git"

    license("MIT")
    maintainers("adamjstewart")

    version("2.8.1", sha256="3d4431567fcf4865a29cfec25c52484382dd38fd46a45fb4f9d473545d64b812")
    version("2.5.3", sha256="ad0761650c8fa56cdc46ee61c564fd4995f07f079965fe732b3a76d109fd3edc")

    patch("inspector-type-params.patch", when="@=2.8.1")

    depends_on("py-flit-core@3.2:3", type="build")
    depends_on("py-flit-core@3.12:3", when="@2.7:", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.10:", when="@2.7:")
        depends_on("py-xxhash", when="@2.7:")
        depends_on("py-tqdm")
        depends_on("py-numpy")
        depends_on("py-scipy")
        depends_on("py-fsspec")
        depends_on("py-jinja2")
        depends_on("py-aiohttp")
        depends_on("py-requests")
        depends_on("py-pyparsing")
        depends_on("py-scikit-learn")
        depends_on("py-psutil@5.8:")

        # Undocumented dependencies
        depends_on("py-torch")
