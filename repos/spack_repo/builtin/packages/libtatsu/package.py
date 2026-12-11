# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Libtatsu(AutotoolsPackage):
    """Client library for the Apple Tatsu Signing Server."""

    homepage = "https://github.com/libimobiledevice/libtatsu"
    url = "https://github.com/libimobiledevice/libtatsu/releases/download/1.1.1/libtatsu-1.1.1.tar.bz2"

    license("LGPL-2.1-or-later")

    version("1.1.1", sha256="18f471f131c1d55ccc02fa09565d870030c6ce92f737b89fe1b3849941ebb303")

    depends_on("c", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("curl@7:")
    depends_on("libplist@2.6:")
