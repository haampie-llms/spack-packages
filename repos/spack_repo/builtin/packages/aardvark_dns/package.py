# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class AardvarkDns(MakefilePackage):
    """Authoritative DNS server for container networks managed by Netavark."""

    homepage = "https://github.com/containers/aardvark-dns"
    url = "https://github.com/containers/aardvark-dns/archive/refs/tags/v2.1.0.tar.gz"

    license("Apache-2.0")

    version("2.1.0", sha256="daf871488603e659b0501224cf0731ac317809b1d1701fc061cb4f6ae39a894f")

    resource(
        name="cargo-vendor",
        url="https://github.com/containers/aardvark-dns/releases/download/v2.1.0/"
        "aardvark-dns-v2.1.0-vendor.tar.gz",
        sha256="6e6366828d4cd2ccf3cfe07657d8aba083045605696b4f74967c2c8340f51500",
        placement="vendor",
        when="@2.1.0",
    )

    patch("close-range-syscall.patch", when="@2.1.0")

    requires("platform=linux")
    depends_on("c", type="build")
    depends_on("rust@1.88:", type="build")

    build_targets = ["build", "CARGO=cargo --offline --locked"]
    sanity_check_is_file = ["libexec/podman/aardvark-dns"]

    def edit(self, spec, prefix):
        mkdirp(".cargo")
        with open(join_path(".cargo", "config.toml"), "w", encoding="utf-8") as config:
            config.write(
                '[source.crates-io]\nreplace-with = "vendored-sources"\n\n'
                '[source.vendored-sources]\ndirectory = "vendor"\n'
            )

    def install(self, spec, prefix):
        make("install", f"PREFIX={prefix}", "SELINUXOPT=")
