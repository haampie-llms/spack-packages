# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyProtoPlus(PythonPackage):
    """Beautiful, Pythonic protocol buffers."""

    homepage = "https://github.com/googleapis/proto-plus-python"
    pypi = "proto-plus/proto-plus-1.23.0.tar.gz"

    version(
        "1.29.0",
        sha256="cfb4e62ad7e13dd18f346cabbda00cab39930d36a05791fd81ddb074d6ee884f",
        url="https://files.pythonhosted.org/packages/46/70/783e33ffbb4466cc154a94f79b869b92a451e2bd45605054e68ff68b7af6/proto_plus-1.29.0.tar.gz",
    )
    version("1.23.0", sha256="89075171ef11988b3fa157f5dbd8b9cf09d65fffee97e29ce403cd8defba19d2")

    depends_on("python@3.10:", when="@1.29:", type=("build", "run"))
    depends_on("py-protobuf@3.19:4", when="@:1.28", type=("build", "run"))
    depends_on("py-protobuf@6.33.5:7", when="@1.29:", type=("build", "run"))

    depends_on("py-setuptools", type="build")
