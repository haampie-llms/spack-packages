# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class LibimobiledeviceGlue(AutotoolsPackage):
    """Common utility functions for libimobiledevice projects."""

    homepage = "https://github.com/libimobiledevice/libimobiledevice-glue"
    url = "https://github.com/libimobiledevice/libimobiledevice-glue/releases/download/1.3.3/libimobiledevice-glue-1.3.3.tar.bz2"

    license("LGPL-2.1-or-later")

    version("1.3.3", sha256="920ce01382a32695f49b23292b4979a03f0afd16c58e8755d8b7f41804acc1a9")

    depends_on("c", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("libplist@2.3.0:")
