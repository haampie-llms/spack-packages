# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.python import PythonExtension

from spack.package import *


class Kcoreaddons(CMakePackage, PythonExtension):
    """KDE Frameworks utilities for applications using Qt Core."""

    homepage = "https://api.kde.org/kcoreaddons/"
    url = "https://download.kde.org/stable/frameworks/6.32/kcoreaddons-6.32.0.tar.xz"

    license("LGPL-2.0-or-later AND LGPL-2.0-only AND LGPL-2.1-only WITH Qt-LGPL-exception-1.1")

    version("6.32.0", sha256="f7373a77afae97099de4359fba13987b46618ccb952f94ddc11c9d31277fe651")

    variant("qml", default=True, description="Build the QML plugin")
    variant("dbus", default=True, when="platform=linux", description="Enable D-Bus support")
    variant("python", default=True, when="platform=linux", description="Build the Python bindings")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.32:", type="build")
    depends_on("qt-base@6.10:")
    depends_on("qt-base+network", when="+qml")
    depends_on("qt-base+dbus", when="+dbus")
    depends_on("qt-declarative@6.10:", when="+qml")
    depends_on("qt-tools@6.10:+linguist", type="build")
    depends_on("pkgconfig", when="platform=linux", type="build")
    depends_on("util-linux", when="platform=linux")
    depends_on("systemd", when="platform=linux")
    depends_on("shared-mime-info@2.1:", type=("build", "run"))

    with when("+python"):
        extends("python@3.9:", type=("build", "link", "run"))
        depends_on("py-pyside6@6.10:", type=("build", "link", "run"))
        depends_on("llvm+clang", type="build")
        depends_on("py-build", type="build")
        depends_on("py-setuptools", type="build")
        depends_on("py-wheel", type="build")

    def url_for_version(self, version):
        series = version.up_to(2)
        return f"https://download.kde.org/stable/frameworks/{series}/kcoreaddons-{version}.tar.xz"

    def cmake_args(self):
        args = [
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define_from_variant("KCOREADDONS_USE_QML", "qml"),
            self.define_from_variant("USE_DBUS", "dbus"),
            self.define("BUILD_PYTHON_BINDINGS", "+python" in self.spec),
            self.define("BUILD_TESTING", self.run_tests),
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
        if "+qml" in self.spec:
            env.prepend_path("QML_IMPORT_PATH", self.prefix.lib.qml)
