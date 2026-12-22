# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class PerlBioEnsemblVariation(Package):
    """The Ensembl Variation Perl API and SQL schema."""

    homepage = "http://www.ensembl.org/info/docs/api/variation/"
    url = "https://github.com/Ensembl/ensembl-variation/archive/release/112.zip"

    maintainers("teaguesterling")

    license("APACHE-2.0", checked_by="teaguesterling")

    # The release branches still receive commits, so download a fixed commit
    for vers, commit, sha in [
        (
            "113",
            "ef88b2df3871cdb3161cb0645437a6e85ce80ec0",
            "a5d5fed2f9e7f885914081abadcbc4d1b1422aa176d6d7e15e03093c00156d09",
        ),
        (
            "112",
            "491cf21d9feeb63bb5a87529b6770ed72fa55861",
            "f42950ca8886426dd4b16031ae10833d758e07f8a2be96c095b687a5723dee7e",
        ),
        (
            "111",
            "c177b94808c70b98444199a0d4e6f5f200e33084",
            "f7bef3454b742a6c77c9e7d28986654ec5996d3d2e4eaf4009c8e16ed3da01a8",
        ),
        (
            "110",
            "93ed352deca5e38357b1403b79e284e5a11dc34d",
            "d014cf7d4286225fff69b14eaff75975fa3835fd2c0063ef092862c3e1397c39",
        ),
    ]:
        version(
            vers,
            sha256=sha,
            url=f"https://github.com/Ensembl/ensembl-variation/archive/{commit}.zip",
        )
        depends_on(f"perl-bio-ensembl@{vers}", when=f"@{vers}")
        depends_on(f"perl-bio-ensembl-io@{vers}", when=f"@{vers}+tools", type="run")
        depends_on(f"perl-bio-ensembl-funcgen@{vers}", when=f"@{vers}", type="run")

    extends("perl")

    variant("sql", default=False, description="Install SQL files")
    variant("schema", default=False, description="Install schema documentation")
    variant("nextflow", default=False, description="Install nextflow workflows")
    variant("scripts", default=False, description="Install additional scripts")
    variant("tools", default=False, description="Install additional tools")
    variant("ld", default=False, description="Compile LD calculation tools")

    depends_on("perl-bioperl@1.6.924")
    depends_on("perl-bio-bigfile")
    depends_on("perl-bio-db-hts")
    depends_on("perl-sereal")
    depends_on("perl-json")
    depends_on("perl-set-intervaltree")
    depends_on("perl-string-approx")
    depends_on("perl-xml-hash-xs")
    depends_on("perl-xml-libxml")
    depends_on("perl-date-manip")

    with when("+ld"):
        depends_on("htslib", type="build")
        depends_on("gmake", type="build")

    phases = ("build", "install")

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        if self.spec.satisfies("+ld"):
            env.set("HTSLIB_DIR", self.spec["htslib"].prefix.include)

    def build(self, spec, prefix):
        if spec.satisfies("+ld"):
            make = which("make", required=True)
            with working_dir("C_code"):
                make()
        if spec.satisfies("+tools"):
            # Fix the fact that phenotype_annotation isn't executable
            chmod = which("chmod", required=True)
            chmod("+x", "tools/phenotype_annotation/phenotype_annotation")

    def install(self, spec, prefix):
        install_tree("modules", prefix.lib.perl5)

        mkdirp(prefix.share.ensembl.variation)
        for extra in ["sql", "schema", "nextflow", "scripts"]:
            if spec.satisfies(f"+{extra}"):
                target = join_path(prefix.share.ensembl, extra)
                install_tree(extra, target)

        for requested, targets in {
            "+ld": ["C_code/calc_genotypes", "C_code/ld_vcf"],
            "+tools": [
                "tools/linkage_disequilibrium/ld_tool",
                "tools/variant_simulator/simulate_variation",
                "tools/phenotype_annotation/phenotype_annotation",
            ],
        }.items():
            if spec.satisfies(requested):
                mkdirp(prefix.bin)
                for target in targets:
                    install(target, prefix.bin)
