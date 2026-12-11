# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyElasticTransport(PythonPackage):
    """Transport classes and utilities shared among Python Elastic client libraries"""

    homepage = "https://github.com/elastic/elastic-transport-python"
    pypi = "elastic-transport/elastic-transport-8.4.0.tar.gz"

    version(
        "9.6.0",
        sha256="94a2896b4447d5e54867854441d35d19ee927e6979404980d631dd8151d201a6",
        url="https://files.pythonhosted.org/packages/a9/c0/869bc90ea94d03f012a2fa7b9300e91c3503e22fcc141f33ca1c0733aeae/elastic_transport-9.6.0.tar.gz",
    )
    version(
        "9.4.3",
        sha256="f38bf3e99cd6c572304350edffa69635be681e26f159fc686208122acd9616fa",
        url="https://files.pythonhosted.org/packages/source/e/elastic-transport/elastic_transport-9.4.3.tar.gz",
    )
    version("8.4.0", sha256="b9ad708ceb7fcdbc6b30a96f886609a109f042c0b9d9f2e44403b3133ba7ff10")

    depends_on("py-setuptools", type="build")
    depends_on("python@3.10:", when="@9.4.3:", type=("build", "run"))
    depends_on("py-urllib3@1.26.2:1", when="@:8", type=("build", "run"))
    depends_on("py-urllib3@2:2", when="@9.4.3:", type=("build", "run"))
    depends_on("py-sniffio", when="@9.4.3:", type=("build", "run"))
    depends_on("py-certifi", type=("build", "run"))
