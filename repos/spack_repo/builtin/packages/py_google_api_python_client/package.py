# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyGoogleApiPythonClient(PythonPackage):
    """The Google API Client for Python is a client library for accessing the
    Plus, Moderator, and many other Google APIs."""

    homepage = "https://github.com/googleapis/google-api-python-client/"
    pypi = "google-api-python-client/google-api-python-client-1.7.10.tar.gz"

    license("Apache-2.0")

    version(
        "2.204.0",
        sha256="383e30162a18d39854ef119163b624cf31ae40473842ccc5baed2375c67abafd",
        url="https://files.pythonhosted.org/packages/c3/6c/6682024ff27fe08464f0f51e03d37cfa48dbdaf718fc2982ce6ae2fb1889/google_api_python_client-2.204.0.tar.gz",
    )
    version("2.80.0", sha256="51dd62d467da7ad3df63c3f0e6fca84266ce50c2218691204b2e8cd651a0719a")
    version("1.7.10", sha256="2e55a5c7b56233c68945b6804c73e253445933f4d485d4e69e321b38772b9dd6")

    depends_on("py-setuptools", type="build")

    depends_on("python@3.10:", when="@2.199:", type=("build", "run"))

    with when("@2.124:"):
        with default_args(type=("build", "run")):
            depends_on("py-httplib2@0.19:0")
            depends_on("py-google-auth@1.32:2")
            depends_on("py-google-auth-httplib2@0.2:0")
        conflicts("^py-google-auth@=2.24.0,=2.25.0")

    with when("@2:"):
        depends_on("py-httplib2@0.15:0", type=("build", "run"))
        depends_on("py-google-auth@1.19:2", type=("build", "run"))
        depends_on("py-google-auth-httplib2@0.1:", type=("build", "run"))
        depends_on("py-google-api-core@1.31.5:1,2.3.1:2", type=("build", "run"))
        depends_on("py-uritemplate@3.0.1:4", type=("build", "run"))

    with when("@:1"):
        depends_on("py-httplib2@0.9.2:", type=("build", "run"))
        depends_on("py-google-auth@1.4.1:", type=("build", "run"))
        depends_on("py-google-auth-httplib2@0.0.3:", type=("build", "run"))
        depends_on("py-six@1.6.1:", type=("build", "run"))
        depends_on("py-uritemplate@3.0.0:", type=("build", "run"))
