# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems import cargo

from spack.package import *


class RpmSequoia(cargo.CargoPackage):
    """Sequoia OpenPGP implementation of the RPM PGP interface."""

    homepage = "https://github.com/rpm-software-management/rpm-sequoia"
    url = "https://github.com/rpm-software-management/rpm-sequoia/archive/refs/tags/v1.10.3.tar.gz"

    license("LGPL-2.0-or-later")

    version("1.10.3", sha256="64de2578534e2d46079050ba79d4c1a462d7aa2cde01e619ecf99b7084e58044")

    variant(
        "crypto",
        default="nettle",
        values=("nettle", "openssl"),
        multi=False,
        description="Cryptographic library used by Sequoia OpenPGP",
    )

    depends_on("rust@1.85:", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("llvm+clang", when="crypto=nettle", type="build")
    depends_on("nettle@3.4.1:3", when="crypto=nettle")
    depends_on("openssl@1.1.1:", when="crypto=openssl")

    conflicts("platform=windows", msg="The RPM package uses the Unix shared-library ABI")


class CargoBuilder(cargo.CargoBuilder):
    def setup_build_environment(self, env):
        env.set("PREFIX", self.prefix)
        env.set("LIBDIR", self.prefix.lib)
        if self.spec.satisfies("crypto=nettle"):
            env.set("LIBCLANG_PATH", self.spec["llvm"].prefix.lib)
        else:
            env.set("OPENSSL_DIR", self.spec["openssl"].prefix)

    def build(self, pkg, spec, prefix):
        backend = spec.variants["crypto"].value
        with working_dir(self.build_directory):
            pkg.module.cargo(
                "rustc",
                "--release",
                "--locked",
                "--lib",
                "--no-default-features",
                "--features",
                f"crypto-{backend}",
                *self.std_build_args,
                "--",
                "-C",
                f"linker={os.environ['CC']}",
            )

    def install(self, pkg, spec, prefix):
        lib = "librpm_sequoia"
        if spec.satisfies("platform=darwin"):
            link = f"{lib}.dylib"
            versioned = f"{lib}.{spec.version}.dylib"
        else:
            link = f"{lib}.so"
            versioned = f"{link}.{spec.version.up_to(1)}"

        mkdirp(prefix.lib.pkgconfig)
        with working_dir(self.build_directory):
            install(join_path("target", "release", link), join_path(prefix.lib, versioned))
            symlink(versioned, join_path(prefix.lib, link))
            install(join_path("target", "release", "rpm-sequoia.pc"), prefix.lib.pkgconfig)
