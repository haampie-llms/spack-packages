# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kconfig(CMakePackage):
    """KDE Frameworks libraries and tools for reading and writing configuration."""

    homepage = "https://api.kde.org/kconfig/"
    url = "https://download.kde.org/stable/frameworks/6.32/kconfig-6.32.0.tar.xz"

    license("LGPL-2.0-or-later AND LGPL-2.0-only AND LGPL-2.1-only AND MIT")

    version("6.32.0", sha256="5ec91eeb6b02db8a8c2e31e3ffdd85165bfa815729a45ca11922369098fd3fcf")

    variant("gui", default=True, description="Build Qt GUI configuration components")
    variant("qml", default=True, when="+gui", description="Build QML configuration components")
    variant("dbus", default=True, when="platform=linux", description="Enable D-Bus support")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.32:", type="build")
    depends_on("qt-base@6.10:")
    depends_on("qt-base+gui", when="+gui")
    depends_on("qt-base+dbus", when="+dbus")
    depends_on("qt-declarative@6.10:", when="+qml")
    depends_on("qt-tools@6.10:+linguist", type="build")

    def url_for_version(self, version):
        series = version.up_to(2)
        return f"https://download.kde.org/stable/frameworks/{series}/kconfig-{version}.tar.xz"

    def cmake_args(self):
        return [
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define_from_variant("KCONFIG_USE_GUI", "gui"),
            self.define("KCONFIG_USE_QML", "+qml" in self.spec),
            self.define_from_variant("USE_DBUS", "dbus"),
            self.define("BUILD_TESTING", self.run_tests),
        ]

    def setup_run_environment(self, env):
        env.prepend_path("XDG_DATA_DIRS", self.prefix.share)
        if "+qml" in self.spec:
            env.prepend_path("QML_IMPORT_PATH", self.prefix.lib.qml)
