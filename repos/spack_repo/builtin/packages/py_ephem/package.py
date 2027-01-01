# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyEphem(PythonPackage):
    """PyEphem provides an ephem Python package for
    performing high-precision astronomy computations."""

    homepage = "https://rhodesmill.org/pyephem/"
    url = "https://github.com/brandon-rhodes/pyephem/archive/v3.7.7.1.tar.gz"

    license("MIT")

    version("4.2.1", sha256="d1232fc4b5861bcaa258709ec1d210f63c8f5d5661f3bfca6ac789880cc83388")
    version("3.7.7.1", sha256="d9d05d85c0d38a79169acaef25964ac9df2d808f0d833354545b9ef681ff584d")

    depends_on("c", type="build")  # generated

    # pip silently replaces distutils with setuptools
    depends_on("py-setuptools", type="build")

    def url_for_version(self, version):
        prefix = "" if version >= Version("4") else "v"
        return f"https://github.com/brandon-rhodes/pyephem/archive/{prefix}{version}.tar.gz"
