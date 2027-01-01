# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PySqlalchemyUtils(PythonPackage):
    """Various utility functions and custom data types for SQLAlchemy."""

    homepage = "https://github.com/kvesteri/sqlalchemy-utils"
    pypi = "sqlalchemy-utils/SQLAlchemy-Utils-0.36.8.tar.gz"

    license("BSD-3-Clause")

    version("0.43.0", sha256="7e8741dbc2c0f992d2181cd69de13de292b3a2a5305a9da832e10d540abcedbf")
    version("0.41.1", sha256="a2181bff01eeb84479e38571d2c0718eb52042f9afd8c194d0d02877e84b7d74")
    version("0.36.8", sha256="fb66e9956e41340011b70b80f898fde6064ec1817af77199ee21ace71d7d6ab0")

    depends_on("python@3.10:", type=("build", "run"), when="@0.43:")
    depends_on("python@3.9:", type=("build", "run"), when="@0.42:")
    depends_on("py-setuptools@77:", type="build", when="@0.42:")
    depends_on("py-setuptools", type="build")
    depends_on("py-six", type=("build", "run"), when="@0.36.8")
    depends_on("py-sqlalchemy@1.0:", type=("build", "run"), when="@0.36.8")
    depends_on("py-sqlalchemy@2:", type=("build", "run"), when="@0.43:")
    depends_on("py-sqlalchemy@1.4:", type=("build", "run"), when="@0.42:")
    depends_on("py-sqlalchemy@1.3:", type=("build", "run"), when="@0.41.1")
    depends_on("py-importlib-metadata", type=("build", "run"), when="@0.41.1 ^python@:3.7")

    def url_for_version(self, version):
        name = "sqlalchemy_utils" if version >= Version("0.42.0") else "SQLAlchemy-Utils"
        return f"https://files.pythonhosted.org/packages/source/s/sqlalchemy-utils/{name}-{version}.tar.gz"
