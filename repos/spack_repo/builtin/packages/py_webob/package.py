# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyWebob(PythonPackage):
    """WebOb provides objects for HTTP requests and responses."""

    homepage = "https://webob.org/"
    pypi = "WebOb/WebOb-1.8.7.tar.gz"

    license("MIT")

    version(
        "1.8.11",
        sha256="aa8c27231070b135c025e567a9cd7eda03f4df71352ffaac740cb6a75f0f81a5",
        url="https://files.pythonhosted.org/packages/source/w/webob/webob-1.8.11.tar.gz",
    )
    version(
        "1.8.7",
        sha256="b64ef5141be559cfade448f044fa45c2260351edcb6a8ef6b7e00c7dcef0c323",
        deprecated=True,
    )

    depends_on("python@2.7:2.8,3.3:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-legacy-cgi@2.6:", when="@1.8.9: ^python@3.13:", type=("build", "run"))
