# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems import go

from spack.package import *


class Etcd(go.GoPackage):
    """etcd is a distributed reliable key-value store for the most
    critical data of a distributed system"""

    homepage = "https://etcd.io/"
    url = "https://github.com/etcd-io/etcd/archive/v3.4.7.tar.gz"

    maintainers("alecbcs")

    license("Apache-2.0")

    version("3.7.4", sha256="b0282ec3148c7cb379ac345efd92d7bc06888f656e6f0902c75918a65d796a76")
    version("3.6.17", sha256="9856e1643abcdcaa44f4747fcb0e7435c8d298559059675b9f8caf8e29764e51")
    version("3.6.12", sha256="43b78c492dd5dd5f012d14af85adf1ea15b25384cd2f8de04d7d68e418e4907a")
    version("3.6.5", sha256="96b2eabaf6da7dd21797152e7d1c1ce27da75926ae10e08a90b7ed0458287a4b")
    version("3.5.36", sha256="808c37876b4a057cd7a76745e3315dd0990133d9b036ef9bb4cab9eba97f2fdb")
    version("3.5.9", sha256="ab24d74b66ba1ed7d2bc391839d961e7215f0f3d674c3a9592dad6dc67a7b223")
    version(
        "3.4.23",
        sha256="055c608c4898d25f23aefbc845ff074bf5e8a07e61ed41dbd5cc4d4f59c93093",
        deprecated=True,
    )

    depends_on("go@1.26:", type="build", when="@3.5.34:3.5,3.6.15:3.6,3.7:")
    depends_on("go@1.25:", type="build", when="@3.6.9:")
    depends_on("go@1.24:", type="build", when="@3.6.5:")
    depends_on("go@1.19:", type="build")
    depends_on("gmake", type="build")


class GoBuilder(go.GoBuilder):
    release_versions = "@3.5.36:3.5,3.6.17:3.6,3.7:"
    release_modules = (("etcd", "server"), ("etcdctl", "etcdctl"), ("etcdutl", "etcdutl"))

    def build(self, pkg, spec, prefix):
        if not spec.satisfies(self.release_versions):
            return super().build(pkg, spec, prefix)

        with working_dir(self.build_directory):
            mkdirp("bin")
            for executable, module in self.release_modules:
                with working_dir(module):
                    pkg.module.go(
                        "build",
                        "-mod=readonly",
                        "-trimpath",
                        "-p",
                        str(pkg.module.make_jobs),
                        "-ldflags",
                        "-s -w",
                        "-o",
                        join_path("..", "bin", executable),
                        ".",
                    )

    def install(self, pkg, spec, prefix):
        if not spec.satisfies(self.release_versions):
            return super().install(pkg, spec, prefix)

        with working_dir(self.build_directory):
            mkdirp(prefix.bin)
            for executable, _ in self.release_modules:
                install(join_path("bin", executable), prefix.bin)
