# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Gpgmepp(CMakePackage):
    """C++ bindings for the GnuPG Made Easy library."""

    homepage = "https://www.gnupg.org/software/gpgme/index.html"
    url = "https://www.gnupg.org/ftp/gcrypt/gpgmepp/gpgmepp-2.2.0.tar.xz"

    license("LGPL-2.1-or-later")

    version("2.2.0", sha256="6651c5f7f801543d5b676719df9fec8053b0a6f5aba40b98ca0d2bee11136f30")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.16:", type="build")
    depends_on("pkgconfig", type="build")

    depends_on("gpgme@2.2.0:")
    depends_on("libgpg-error@1.47:")
