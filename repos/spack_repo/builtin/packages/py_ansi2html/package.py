# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAnsi2html(PythonPackage):
    """Convert text with ansi color codes to HTML"""

    homepage = "https://github.com/pycontribs/ansi2html"
    pypi = "ansi2html/ansi2html-1.6.0.tar.gz"

    maintainers("dorton21")

    license("LGPL-3.0-or-later")

    version("1.9.5", sha256="ae17e92f1d6cac0e67d367e07fb0ba8a23dac8f193fc5d7a8c8a50fe5ddd95a4")
    version("1.6.0", sha256="0f124ea7efcf3f24f1f9398e527e688c9ae6eab26b0b84e1299ef7f94d92c596")

    depends_on("python@3.10:", when="@1.9.5:", type=("build", "run"))
    depends_on("py-setuptools@45:", when="@1.9.1:", type="build")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools-scm@7:", when="@1.9.1:", type="build")
    depends_on("py-pip", type="build")
