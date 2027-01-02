# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPythonsollya(PythonPackage):
    """Python wrapper for the Sollya library"""

    homepage = "https://gitlab.com/metalibm-dev/pythonsollya"
    url = "https://gitlab.com/metalibm-dev/pythonsollya/-/archive/release-0.4.0-alpha0/pythonsollya-release-0.4.0-alpha0.tar.gz"

    license("CECILL-2.1")

    version(
        "0.4.0-alpha0", sha256="faac899744c92b1d20980cadef309cd5610d79722322e97940ff142c207c41b5"
    )
    version(
        "0.3.0",
        url="https://gitlab.com/metalibm-dev/pythonsollya/-/archive/0.3/pythonsollya-0.3.tar.gz",
        sha256="cdccd0c5549247ad7498546095544d8d01e78bcb4a3e55c32d6daea6b845b6b9",
        preferred=True,
    )

    depends_on("c", type="build")

    depends_on("gmake", type="build")
    depends_on("py-cython@:0", type="build")
    depends_on("py-six", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("libffi", type="build")
    depends_on("sollya", type=("build", "link"))
    depends_on("py-bigfloat", type=("build", "run"))
    depends_on("mpfi", type=("build", "link"))

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        # sollya.h includes headers of these packages, and is preprocessed without compiler wrapper
        for name in ("gmp", "mpfi", "mpfr"):
            env.prepend_path("CPATH", self.spec[name].prefix.include)

    @run_before("install")
    def patch(self):
        filter_file("PYTHON ?= python2", f"PYTHON ?= {python.path}", "GNUmakefile", string=True)
        filter_file(
            "SOLLYA_DIR = /usr/local",
            f"SOLLYA_DIR = {self.spec['sollya'].prefix}",
            "GNUmakefile",
            string=True,
        )
