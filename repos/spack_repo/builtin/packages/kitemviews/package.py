# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kitemviews(CMakePackage):
    """KDE frameworks widgets and extensions for Qt's model/view classes."""

    homepage = "https://api.kde.org/kitemviews-index.html"
    url = "https://download.kde.org/stable/frameworks/6.32/kitemviews-6.32.0.tar.xz"

    license("LGPL-2.0-or-later")

    version("6.32.0", sha256="fcd869d9e7cea6e296ae0240a6fab07f31762afcc3f427381db703f9fddaef28")

    variant("designer", default=True, description="Build the Qt Designer widget plugin")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.32:", type="build")
    depends_on("qt-base@6.10:+gui+widgets")
    depends_on("qt-tools@6.10:+linguist", type="build")
    depends_on("qt-tools+designer", when="+designer", type=("build", "link"))

    def url_for_version(self, version):
        series = version.up_to(2)
        return f"https://download.kde.org/stable/frameworks/{series}/kitemviews-{version}.tar.xz"

    def cmake_args(self):
        return [
            self.define("BUILD_TESTING", self.run_tests),
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define_from_variant("BUILD_DESIGNERPLUGIN", "designer"),
            self.define("KDE_INSTALL_QTPLUGINDIR", "lib/plugins"),
        ]

    def setup_run_environment(self, env):
        if "+designer" in self.spec:
            env.prepend_path("QT_PLUGIN_PATH", self.prefix.lib.plugins)
