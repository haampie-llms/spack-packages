# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyApscheduler(PythonPackage):
    """In-process task scheduler with Cron-like capabilities."""

    homepage = "https://github.com/agronholm/apscheduler"
    pypi = "APScheduler/APScheduler-3.6.3.tar.gz"

    license("MIT")

    version("3.6.3", sha256="3bb5229eed6fbbdafc13ce962712ae66e175aa214c69bed35a06bffcf0c5e244")
    version("3.3.1", sha256="f68874dff1bdffcc6ce3adb7840c1e4d162c609a3e3f831351df30b75732767b")
    version("2.1.0", sha256="3b4b44387616902ad6d13122961013630eb25519937e5aa7c450de85656c9753")

    depends_on("python@:3.9", when="@3:3.5", type=("build", "run"))

    depends_on("py-setuptools@0.7:", type="build")
    depends_on("py-setuptools@:81", when="@3:3.10.1", type=("build", "run"))
    depends_on("py-setuptools-scm", when="@3:", type="build")

    depends_on("py-six@1.4.0:", type=("build", "run"))
    depends_on("py-pytz", type=("build", "run"))
    depends_on("py-tzlocal@1.2:", type=("build", "run"))
    depends_on("py-tzlocal@:2", when="@:3.8.0", type=("build", "run"))
