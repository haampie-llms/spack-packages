# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyGoogleAuthHttplib2(PythonPackage):
    """Google Authentication Library: httplib2 transport."""

    homepage = (
        "https://github.com/googleapis/google-cloud-python/tree/main/packages/google-auth-httplib2"
    )
    pypi = "google-auth-httplib2/google-auth-httplib2-0.0.3.tar.gz"

    license("Apache-2.0")

    version(
        "0.4.4",
        sha256="b931de392c20cfaa351cd789274922bd8cdc001e0e9e96de31b39d71347f8e16",
        url="https://files.pythonhosted.org/packages/source/g/google-auth-httplib2/google_auth_httplib2-0.4.4.tar.gz",
    )
    version("0.1.0", sha256="a07c39fd632becacd3f07718dfd6021bf396978f03ad3ce4321d060015cc30ac")
    version("0.0.3", sha256="098fade613c25b4527b2c08fa42d11f3c2037dda8995d86de0745228e965d445")

    depends_on("py-setuptools", type="build")
    depends_on("python@3.10:", when="@0.4.4:", type=("build", "run"))
    depends_on("py-google-auth@2.14.1:2", when="@0.4.4:", type=("build", "run"))
    depends_on("py-httplib2@0.19:0", when="@0.4.4:", type=("build", "run"))
    depends_on("py-google-auth", type=("build", "run"))
    depends_on("py-httplib2@0.15:", when="@0.1:", type=("build", "run"))
    depends_on("py-httplib2@0.9.1:", type=("build", "run"))
    depends_on("py-six", when="@0.1", type=("build", "run"))
