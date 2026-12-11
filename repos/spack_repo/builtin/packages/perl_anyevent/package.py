# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlAnyevent(PerlPackage):
    """Provide a common interface to event loops in Perl."""

    homepage = "https://metacpan.org/dist/AnyEvent"
    url = "https://cpan.metacpan.org/authors/id/M/ML/MLEHMANN/AnyEvent-7.17.tar.gz"

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version("7.17", sha256="50beea689c098fe4aaeb83806c40b9fe7f946d5769acf99f849f099091a4b985")

    depends_on("perl-canary-stability", type="build")

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        env.set("PERL_CANARY_STABILITY_NOPROMPT", "1")
