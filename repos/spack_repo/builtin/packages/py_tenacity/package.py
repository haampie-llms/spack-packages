# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTenacity(PythonPackage):
    """Retrying library for Python"""

    homepage = "https://github.com/jd/tenacity"
    pypi = "tenacity/tenacity-6.3.1.tar.gz"

    supplier = "Person: Julien Danjou"

    maintainers("LydDeb")

    license("Apache-2.0", checked_by="LydDeb")

    version("9.2.1", sha256="a606b5c808d0cded4a359d5b9932d867ff2a6a6b64d37350260fd01bbdf83839")
    version("9.1.4", sha256="adb31d4c263f2bd041081ab33b498309a57c77f9acf2db65aadf0898179cf93a")
    version("8.2.2", sha256="43af037822bd0029025877f3b2d97cc4d7bb0c2991000a3d59d71517c5c969e0")
    version("8.0.1", sha256="43242a20e3e73291a28bcbcacfd6e000b02d3857a9a9fff56b297a27afdc932f")
    version("6.3.1", sha256="e14d191fb0a309b563904bbc336582efe2037de437e543b38da749769b544d7f")

    depends_on("python@3.10:", when="@9.1.4:", type=("build", "run"))
    depends_on("py-setuptools@21:", when="@:9.2.0", type="build")
    depends_on("py-hatchling@1.26:", when="@9.2.1:", type="build")
    depends_on("py-hatch-vcs", when="@9.2.1:", type="build")
    depends_on("py-setuptools-scm@3.4:+toml", when="@:9.2.0", type="build")

    depends_on("py-six@1.9.0:", type=("build", "run"), when="@:7")

    conflicts("^py-setuptools@24.0.0,34.0.0:34.0.3,34.1.0:34.1.1,34.2.0,34.3.0:34.3.2,36.2.0")
