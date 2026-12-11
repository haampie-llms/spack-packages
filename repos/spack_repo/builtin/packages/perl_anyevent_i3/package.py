# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlAnyeventI3(PerlPackage):
    """Communicate with the i3 window manager over its IPC socket."""

    homepage = "https://metacpan.org/dist/AnyEvent-I3"
    url = "https://cpan.metacpan.org/authors/id/M/MS/MSTPLBG/AnyEvent-I3-0.19.tar.gz"

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version("0.19", sha256="1bcd3b60db3d5560148de791353e8af1172264f5a85e77197b9ffc041dac483a")

    conflicts("platform=windows", msg="AnyEvent::I3 requires Unix domain sockets")

    depends_on("perl-anyevent", type=("build", "run"))
    depends_on("perl-json-xs", type=("build", "run"))
