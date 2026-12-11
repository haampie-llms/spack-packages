# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Libimobiledevice(AutotoolsPackage):
    """Library to communicate with iOS devices natively."""

    homepage = "https://www.libimobiledevice.org/"
    url = "https://www.libimobiledevice.org/downloads/libimobiledevice-1.2.0.tar.bz2"
    git = "https://git.libimobiledevice.org/libimobiledevice.git"

    license("LGPL-2.1-or-later")

    version("master", branch="master")
    version(
        "1.4.0",
        sha256="23cc0077e221c7d991bd0eb02150a0d49199bcca1ddf059edccee9ffd914939d",
        url="https://github.com/libimobiledevice/libimobiledevice/releases/download/1.4.0/libimobiledevice-1.4.0.tar.bz2",
    )
    version("1.2.0", sha256="786b0de0875053bf61b5531a86ae8119e320edab724fc62fe2150cc931f11037")

    depends_on("autoconf", type="build", when="@master")
    depends_on("automake", type="build", when="@master")
    depends_on("libtool", type="build", when="@master")
    depends_on("pkgconfig", type="build")
    depends_on("libplist")
    depends_on("libtasn1")
    depends_on("libusbmuxd")
    depends_on("openssl")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    with when("@:1.2"):
        depends_on("libplist@1.11:2.1")
        depends_on("libusbmuxd@1.0.9:2.0.1")

    with when("@1.4.0:"):
        depends_on("libimobiledevice-glue@1.3:")
        depends_on("libplist@2.3:")
        depends_on("libtatsu@1.0.3:")
        depends_on("libusbmuxd@2.0.2:")
        depends_on("readline")

    def configure_args(self):
        return [
            "--disable-dependency-tracking",
            "--disable-silent-rules",
            "--enable-debug-code",
            "--without-cython",
        ]
