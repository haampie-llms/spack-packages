# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RHdoDb(RPackage):
    """A set of annotation maps describing the entire Human Disease Ontology.

    A set of annotation maps describing the entire Human Disease Ontology
    assembled using data from DO.  Its annotation data comes from
    https://github.com/DiseaseOntology/HumanDiseaseOntology/tree/main/src/ontology."""

    url = "https://bioconductor.org/packages/release/data/annotation/src/contrib/HDO.db_0.99.1.tar.gz"
    bioc = "HDO.db"

    version("1.0.0", sha256="04b951ada0ae9f0ed002c22966db70b910c2a91d139f8f706016556667370240")
    version("0.99.1", sha256="c17cf28d06621d91148a64d47fdeaa906d8621aba7a688715fb9571a55f7cf92")

    depends_on("r@4.2.0:", type=("build", "run"))
    depends_on("r-annotationdbi", type=("build", "run"))
    depends_on("r-dbi", type=("build", "run"), when="@1.0.0:")

    def url_for_version(self, version):
        release = "3.24" if version >= Version("1.0.0") else "3.18"
        return f"https://bioconductor.org/packages/{release}/data/annotation/src/contrib/HDO.db_{version}.tar.gz"
