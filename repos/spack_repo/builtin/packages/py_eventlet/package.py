# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyEventlet(PythonPackage):
    """Concurrent networking library for Python"""

    homepage = "https://github.com/eventlet/eventlet"
    pypi = "eventlet/eventlet-0.41.3.tar.gz"

    license("MIT")

    version("0.41.4", sha256="8921bea095741145b8a075e0d1ea3395b9518512926256a41ea0cb60bd57f73b")
    version(
        "0.22.0",
        sha256="c4cc92268b82eb94d5e0de0592159157d68122d394f480e3f9a9d6ddb695655e",
        url="https://github.com/eventlet/eventlet/archive/refs/tags/v0.22.0.tar.gz",
        deprecated=True,
    )

    with default_args(type="build"):
        depends_on("py-setuptools", when="@:0.33")
        depends_on("py-hatchling@1.12.2:", when="@0.34.1:")
        depends_on("py-hatch-vcs@0.3:", when="@0.34.1:")

    depends_on("py-greenlet@0.3:", when="@:0.33")

    with default_args(type=("build", "run")):
        depends_on("python@3.7:", when="@0.34.1:")
        depends_on("python@3.8:", when="@0.39:")
        depends_on("python@3.9:", when="@0.40:")
        depends_on("python@3.10:", when="@0.41:")
        depends_on("py-dnspython@1.15:", when="@0.24:")
        depends_on("py-greenlet@1:", when="@0.34.1:0.41.0,0.41.2:")
        depends_on("py-greenlet@:3.3", when="@0.41.1")
