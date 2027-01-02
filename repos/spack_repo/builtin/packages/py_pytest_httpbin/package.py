# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPytestHttpbin(PythonPackage):
    """Easily test your HTTP library against a local copy of httpbin"""

    homepage = "https://github.com/kevin1024/pytest-httpbin"
    pypi = "pytest-httpbin/pytest-httpbin-1.0.0.tar.gz"

    license("MIT")

    version("2.1.0", sha256="d40579838443228327f9fe4f08d9338bee8885c29fe933e5f2d58c20a26c33c6")
    version("1.0.0", sha256="d8ce547f42423026550ed7765f6c6d50c033b43025e8592270a7abf970e19b72")
    version("0.2.3", sha256="c5b698dfa474ffc9caebcb35e34346b753eb226aea5c2e1b69fefedbcf161bf8")
    version("0.0.7", sha256="03af8a7055c8bbcb68b14d9a14c103c82c97aeb86a8f1b29cd63d83644c2f021")

    depends_on("python@3.8:", when="@2.1:", type=("build", "run"))
    depends_on("py-setuptools@61.2:", when="@2.1:", type="build")
    depends_on("py-setuptools", type="build")
    depends_on("py-flask", when="@:0.2", type=("build", "run"))
    depends_on("py-decorator", when="@:0.2", type=("build", "run"))
    depends_on("py-httpbin", type=("build", "run"))
    depends_on("py-pytest", type=("build", "run"))
    depends_on("py-six", when="@:1", type=("build", "run"))

    def url_for_version(self, version):
        name = "pytest_httpbin" if version >= Version("2.1.0") else "pytest-httpbin"
        return f"https://files.pythonhosted.org/packages/source/p/pytest-httpbin/{name}-{version}.tar.gz"
