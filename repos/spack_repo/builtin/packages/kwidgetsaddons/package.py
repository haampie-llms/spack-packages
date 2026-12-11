# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.python import PythonExtension

from spack.package import *


class Kwidgetsaddons(CMakePackage, PythonExtension):
    """KDE Frameworks widgets and dialogs for Qt Widgets applications."""

    homepage = "https://api.kde.org/kwidgetsaddons/"
    url = "https://download.kde.org/stable/frameworks/6.32/kwidgetsaddons-6.32.0.tar.xz"

    license("LGPL-2.0-or-later AND LGPL-2.0-only AND LGPL-2.1-or-later")

    version("6.32.0", sha256="53b2f5a65df51be4c15ed14c936aad480ab3e3425a4ea6ed95897ee48e173de9")

    variant("designer", default=True, description="Build the Qt Designer widget plugin")
    variant("python", default=True, when="platform=linux", description="Build the Python bindings")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.32:", type="build")
    depends_on("qt-base@6.10:+gui+widgets")
    depends_on("qt-tools@6.10:+linguist", type="build")
    depends_on("qt-tools+designer", when="+designer", type=("build", "link", "run"))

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
            f"https://download.kde.org/stable/frameworks/{series}/kwidgetsaddons-{version}.tar.xz"
        )

    def cmake_args(self):
        args = [
            self.define_from_variant("BUILD_DESIGNERPLUGIN", "designer"),
            self.define("BUILD_PYTHON_BINDINGS", "+python" in self.spec),
            self.define("BUILD_TESTING", self.run_tests),
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define("KDE_INSTALL_QTPLUGINDIR", "lib/plugins"),
        ]
        if "+python" in self.spec:
            pyside = self.spec["py-pyside6"]
            site_packages = join_path(pyside.prefix, self.spec["python"].package.platlib)
            args.extend(
                [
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
        if "+designer" in self.spec:
            env.prepend_path("QT_PLUGIN_PATH", self.prefix.lib.plugins)
