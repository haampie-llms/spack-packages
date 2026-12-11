# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.python import PythonExtension

from spack.package import *


class Knotifications(CMakePackage, PythonExtension):
    """KDE Frameworks library for desktop notifications."""

    homepage = "https://invent.kde.org/frameworks/knotifications"
    url = "https://download.kde.org/stable/frameworks/6.32/knotifications-6.32.0.tar.xz"

    license("LGPL-2.0-only AND LGPL-2.0-or-later AND LGPL-2.1-only")

    version("6.32.0", sha256="5da86674bfbe532427f2ea52c86e6d5220cdfb8d0fadb8cbec2ba53d48ec5be9")

    variant("python", default=True, when="platform=linux", description="Build the Python bindings")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.32:", type="build")
    depends_on("qt-base@6.10: +gui")
    depends_on("qt-base +dbus", when="platform=linux")
    depends_on("qt-declarative@6.10:")
    depends_on("kconfig@6.32:")
    depends_on("libcanberra", when="platform=linux")

    with when("+python"):
        extends("python@3.9:", type=("build", "link", "run"))
        depends_on("py-pyside6@6.10:", type=("build", "link", "run"))
        depends_on("llvm+clang", type="build")
        depends_on("py-build", type="build")
        depends_on("py-setuptools", type="build")
        depends_on("py-wheel", type="build")

    def url_for_version(self, version):
        series = version.up_to(2)
        return (
            f"https://download.kde.org/stable/frameworks/{series}/knotifications-{version}.tar.xz"
        )

    def cmake_args(self):
        args = [
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define("BUILD_TESTING", self.run_tests),
            self.define("BUILD_PYTHON_BINDINGS", "+python" in self.spec),
        ]
        if "+python" in self.spec:
            python = self.spec["python"].package
            site_packages = join_path(self.spec["py-pyside6"].prefix, python.platlib)
            args.extend(
                [
                    self.define("Python_EXECUTABLE", python.command.path),
                    self.define("Python3_EXECUTABLE", python.command.path),
                    self.define(
                        "PySide6_DIR", join_path(site_packages, "PySide6/lib/cmake/PySide6")
                    ),
                    self.define(
                        "Shiboken6_DIR", join_path(site_packages, "shiboken6/lib/cmake/Shiboken6")
                    ),
                ]
            )
        return args

    def setup_run_environment(self, env):
        env.prepend_path("XDG_DATA_DIRS", self.prefix.share)
        env.prepend_path("QML_IMPORT_PATH", self.prefix.lib.qml)
