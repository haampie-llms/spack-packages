# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Solid(CMakePackage):
    """KDE frameworks library for querying and interacting with hardware devices."""

    homepage = "https://api.kde.org/solid-index.html"
    url = "https://download.kde.org/stable/frameworks/6.32/solid-6.32.0.tar.xz"

    license("LGPL-2.1-only OR LGPL-3.0-only")

    version("6.32.0", sha256="9620a6065403c5097fce0518abb7d4f038f4f11327e7ce94094ae9561bce0008")

    variant("dbus", default=True, when="platform=linux", description="Build D-Bus backends")
    variant("udev", default=True, when="platform=linux", description="Build Linux udev support")
    variant("imobile", default=False, description="Build the optional iOS device backend")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.32:", type="build")
    depends_on("bison@3.0:", type="build")
    depends_on("flex", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("qt-base@6.10:+gui")
    depends_on("qt-base+dbus", when="+dbus")
    depends_on("qt-base+network", when="platform=windows")
    depends_on("qt-tools@6.10:+linguist", type="build")
    depends_on("util-linux", when="platform=linux")
    depends_on("systemd", when="+udev")
    depends_on("libimobiledevice", when="+imobile")
    depends_on("libplist", when="+imobile")

    def url_for_version(self, version):
        series = version.up_to(2)
        return f"https://download.kde.org/stable/frameworks/{series}/solid-{version}.tar.xz"

    def cmake_args(self):
        imobile = "+imobile" in self.spec
        return [
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define("BUILD_TESTING", self.run_tests),
            self.define("USE_DBUS", "+dbus" in self.spec),
            self.define("UDEV_DISABLED", "+udev" not in self.spec),
            self.define("CMAKE_REQUIRE_FIND_PACKAGE_IMobileDevice", imobile),
            self.define("CMAKE_REQUIRE_FIND_PACKAGE_PList", imobile),
            self.define("CMAKE_DISABLE_FIND_PACKAGE_IMobileDevice", not imobile),
            self.define("CMAKE_DISABLE_FIND_PACKAGE_PList", not imobile),
        ]
