# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlNetServer(PerlPackage):
    """Extensible Perl internet server"""

    homepage = "https://metacpan.org/pod/Net::Server"
    url = "https://cpan.metacpan.org/authors/id/R/RH/RHANDOM/Net-Server-2.014.tar.gz"

    maintainers("EbiArnie")

    license("Artistic-1.0-Perl OR GPL-1.0-or-later")

    version(
        "2.018",
        sha256="4d6bd1adb0de600d6b44b9a8629b943fe86700b055186791ea397b7cf3a456b3",
        url="https://cpan.metacpan.org/authors/id/B/BB/BBB/Net-Server-2.018.tar.gz",
    )
    version("2.014", sha256="3406b9ca5a662a0075eed47fb78de1316b601c94f62a0ee34a5544db9baa3720")
