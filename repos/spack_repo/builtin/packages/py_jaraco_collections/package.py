# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyJaracoCollections(PythonPackage):
    """Container data structures and helpers for Python."""

    homepage = "https://github.com/jaraco/jaraco.collections"
    pypi = "jaraco_collections/jaraco_collections-5.2.1.tar.gz"

    license("MIT")

    version("5.2.1", sha256="dab81970bad6f0ab53b20745f1b01da37926e4c0fcd425046aa45e0d8efa18ed")

    with default_args(type="build"):
        depends_on("py-setuptools@77:")
        depends_on("py-setuptools-scm@3.4.1:+toml")
        depends_on("py-coherent-licensed")

    with default_args(type=("build", "run")):
        depends_on("python@3.9:")
        depends_on("py-jaraco-text")
