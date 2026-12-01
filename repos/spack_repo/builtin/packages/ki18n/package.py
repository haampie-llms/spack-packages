# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Ki18n(CMakePackage):
    """KDE Frameworks internationalization libraries and translation tools."""

    homepage = "https://api.kde.org/ki18n/"
    url = "https://download.kde.org/stable/frameworks/6.32/ki18n-6.32.0.tar.xz"

    license("LGPL-2.0-or-later AND LGPL-2.1-only AND ODbL-1.0")

    version("6.32.0", sha256="b574b381e7510cf3b14d6a16f6ed5670220f10df7f2494c21a579d20ca1d017f")

    variant("qml", default=True, description="Build QML and scripted translation support")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("extra-cmake-modules@6.32:", type="build")
    depends_on("gettext", type=("build", "link", "run"))
    depends_on("iso-codes", type=("build", "run"))
    depends_on("python", type=("build", "run"))
    depends_on("qt-base@6.10:")
    depends_on("qt-declarative@6.10:", when="+qml")

    def url_for_version(self, version):
        series = version.up_to(2)
        return f"https://download.kde.org/stable/frameworks/{series}/ki18n-{version}.tar.xz"

    def cmake_args(self):
        return [
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define_from_variant("BUILD_WITH_QML", "qml"),
            self.define("BUILD_TESTING", self.run_tests),
        ]

    def setup_run_environment(self, env):
        env.prepend_path("XDG_DATA_DIRS", self.spec["iso-codes"].prefix.share)
        env.prepend_path("XDG_DATA_DIRS", self.prefix.share)
        if "+qml" in self.spec:
            env.prepend_path("QML_IMPORT_PATH", self.prefix.lib.qml)
