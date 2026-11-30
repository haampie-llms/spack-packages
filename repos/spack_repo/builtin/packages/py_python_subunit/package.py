# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPythonSubunit(PythonPackage):
    """Python implementation of subunit test streaming protocol."""

    homepage = "https://launchpad.net/subunit"
    pypi = "python-subunit/python-subunit-1.3.0.tar.gz"

    license("Apache-2.0 OR BSD-3-Clause")

    version(
        "1.4.6",
        sha256="31fe6a7b35550b0d72da98caaa6ba64c547d9346c2846b845cb5c781849e2762",
        url="https://files.pythonhosted.org/packages/source/p/python-subunit/python_subunit-1.4.6.tar.gz",
    )
    version("1.3.0", sha256="9607edbee4c1e5a30ff88549ce8d9feb0b9bcbcb5e55033a9d76e86075465cbb")

    depends_on("python@3.6:", when="@1.4.1:", type=("build", "run"))
    depends_on("python@3.7:", when="@1.4.3:", type=("build", "run"))
    depends_on("python@3.10:", when="@1.4.5:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@43:", when="@1.4.1:", type="build")
    depends_on("py-setuptools@61.2:", when="@1.4.5:", type="build")
    depends_on("py-extras", when="@:1.4.2", type=("build", "run"))
    depends_on("py-iso8601", when="@1.4.3:", type=("build", "run"))
    depends_on("py-testtools@0.9.34:", type=("build", "run"))
    depends_on("py-testtools@2.7:", when="@1.4.5:", type=("build", "run"))
    depends_on("py-pyyaml", when="@1.4.6:", type=("build", "run"))
