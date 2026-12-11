# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPytestBenchmark(PythonPackage):
    """A pytest fixture for benchmarking code."""

    homepage = "https://github.com/ionelmc/pytest-benchmark"
    pypi = "pytest-benchmark/pytest-benchmark-3.2.3.tar.gz"

    license("BSD-2-Clause")

    version(
        "5.3.1",
        sha256="c1ee70a58f9bfb1ac955cc634247a340b0df7bcb949071cfca396f16c6fc3516",
        url="https://files.pythonhosted.org/packages/13/d1/1bc61155de46f25473a06476ad1b3a94f96d40d49cfa98f82c1184117808/pytest_benchmark-5.3.1.tar.gz",
    )
    version("3.2.3", sha256="ad4314d093a3089701b24c80a05121994c7765ce373478c8f4ba8d23c9ba9528")

    depends_on("python@2.7:2.8,3.5:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-pytest@3.8:", type=("build", "run"))
    depends_on("py-py-cpuinfo", type=("build", "run"), when="@:5.2")

    with when("@5.3:"):
        depends_on("python@3.10:", type=("build", "run"))
        depends_on("py-setuptools@80:", type="build")
        depends_on("py-pytest@8.1:", type=("build", "run"))
        depends_on("py-py-cpuinfo2@10.1:", type=("build", "run"))
