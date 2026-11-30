# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPyreExtensions(PythonPackage):
    """Type annotations, runtime helpers and backports for the Pyre type checker."""

    homepage = "https://github.com/meta/pyre-check/tree/main/pyre_extensions"
    pypi = "pyre_extensions/pyre_extensions-0.0.32.tar.gz"

    license("MIT")

    version("0.0.32", sha256="5396715f14ea56c4d5fd0a88c57ca7e44faa468f905909edd7de4ad90ed85e55")

    depends_on("py-setuptools", type="build")
    depends_on("py-typing-extensions", type=("build", "run"))
    depends_on("py-typing-inspect", type=("build", "run"))
