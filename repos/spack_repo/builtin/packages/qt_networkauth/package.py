# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.packages.qt_base.package import QtPackage

from spack.package import *


class QtNetworkauth(QtPackage):
    """Qt APIs for authorization using OAuth and OpenID Connect."""

    homepage = "https://doc.qt.io/qt-6/qtnetworkauth-index.html"
    license("LicenseRef-Qt-Commercial OR GPL-3.0-only")

    version(
        "6.11.2",
        sha256="0c83c23077ab7824393fa15bb0015c3c5acaf5678544aa789e3fcbb4d41fa05b",
        url="https://download.qt.io/official_releases/qt/6.11/6.11.2/submodules/"
        "qtnetworkauth-everywhere-src-6.11.2.tar.xz",
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("qt-base@=6.11.2+network", when="@=6.11.2")
