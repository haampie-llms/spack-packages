# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyYq(PythonPackage):
    """yq takes YAML input, converts it to JSON, and pipes it to jq"""

    homepage = "https://github.com/kislyuk/yq"
    pypi = "yq/yq-2.12.2.tar.gz"

    maintainers("qwertos")

    license("Apache-2.0")

    version("4.4.5", sha256="e17b21a927d04ae33f61a7284351b69b0a539bfb73b852a04a907b79bcd15de2")
    version("2.12.2", sha256="2f156d0724b61487ac8752ed4eaa702a5737b804d5afa46fa55866951cd106d2")

    depends_on("python@3.6:", when="@2.13:", type=("build", "run"))
    depends_on("python@3.8:", when="@3.4.3:", type=("build", "run"))
    depends_on("py-setuptools", when="@:3", type="build")
    depends_on("py-setuptools", when="@:2.12", type="run")
    depends_on("py-hatchling", when="@4:", type="build")
    depends_on("py-hatch-vcs", when="@4:", type="build")
    depends_on("py-toml@0.10.0:", when="@:3.1", type=("build", "run"))
    depends_on("py-tomlkit@0.11.7:", when="@=3.2.0", type=("build", "run"))
    depends_on("py-tomlkit@0.11.6:", when="@3.2.1:", type=("build", "run"))
    depends_on("py-pyyaml@3.11:", type=("build", "run"))
    depends_on("py-pyyaml@5.3.1:", when="@2.13:", type=("build", "run"))
    depends_on("py-argcomplete@1.8.1:", type=("build", "run"))
    depends_on("py-xmltodict@0.11.0:", type=("build", "run"))
    depends_on("jq", type="run")
