# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlGetoptLongDescriptive(PerlPackage):
    """Getopt::Long, but simpler and more powerful"""

    homepage = "https://metacpan.org/pod/Getopt::Long::Descriptive"
    url = "https://cpan.metacpan.org/authors/id/H/HD/HDP/Getopt-Long-Descriptive-0.088.tar.gz"

    maintainers("EbiArnie")

    license("Artistic-1.0-Perl OR GPL-1.0-or-later")

    version(
        "0.117",
        sha256="18cba2392a0b7550bbc3d7c98c6fc5d81f6699d308e4a17e1a143ba4521005a3",
        url="https://cpan.metacpan.org/authors/id/R/RJ/RJBS/Getopt-Long-Descriptive-0.117.tar.gz",
    )
    version("0.088", sha256="5008d3694280087e03280208637916ba968013c54bee863a3c3e1185368f9e65")

    depends_on("perl@5.12.0:", type=("build", "link", "run", "test"))
    # Getopt::Long 2.55 or newer is available in the Perl core from 5.39.5.
    depends_on("perl@5.39.5:", when="@0.112:", type=("build", "link", "run", "test"))
    depends_on("perl-params-validate@0.97:", type=("build", "run", "test"))
    depends_on("perl-sub-exporter@0.972:", type=("build", "run", "test"))
    depends_on("perl-cpan-meta-check@0.011:", when="@0.100:", type="test")
    depends_on("perl-test-fatal", when="@0.095:", type="test")
    depends_on("perl-test-warnings", when="@0.095:", type="test")
