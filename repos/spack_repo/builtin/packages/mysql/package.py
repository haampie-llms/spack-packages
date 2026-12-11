# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.packages.boost.package import Boost

from spack.package import *


class Mysql(CMakePackage):
    """MySQL is an open source relational database management system."""

    homepage = "https://www.mysql.com/"
    url = "https://dev.mysql.com/get/Downloads/MySQL-8.0/mysql-8.0.15.tar.gz"

    license("GPL-2.0-only", when="@26.10:")

    version("26.10.0.1", sha256="3d91f6b127ffd2fbd04794c1a11a364a4c73f89c8c44d1e2a07f5661a1b7a46a")
    version("8.0.35", sha256="917c5ed38704e99211185ce4be24e33a8c19c91241ed73af4181a6f38d1574c2")

    variant("client_only", default=False, description="Build and install client only.")
    variant(
        "cxxstd",
        default="17",
        values=("17",),
        multi=False,
        description="Use the specified C++ standard when building.",
        when="@:8.0.35",
    )
    variant(
        "cxxstd",
        default="23",
        values=("23",),
        multi=False,
        description="Use the specified C++ standard when building.",
        when="@26.10:",
    )

    # Server code has a macro 'byte', which conflicts with C++17's
    # std::byte.
    conflicts("cxxstd=17", when="@:8.0.35 ~client_only")
    conflicts("%gcc@:10", when="@26.10: platform=linux")
    conflicts("%clang@:13", when="@26.10: platform=linux")

    provides("mysql-client")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    # https://dev.mysql.com/doc/refman/8.0/en/source-installation.html
    # https://dev.mysql.com/doc/refman/8.0/en/source-configuration-options.html

    # See CMAKE_MINIMUM_REQUIRED in CMakeLists.txt
    depends_on("cmake@3.8.0:", type="build", when="platform=win32")
    depends_on("cmake@3.9.2:", type="build", when="platform=darwin")
    depends_on("cmake@3.4.0:", type="build", when="platform=solaris")
    depends_on("cmake@2.8.12:", type="build")
    depends_on("cmake@3.17.5:", type="build", when="@26.10:")
    depends_on("cmake@3.19:", type="build", when="@26.10: platform=darwin")

    depends_on("gmake@3.75:", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("doxygen", type="build", when="@:8.0.35")

    # Each version of MySQL requires a specific version of boost
    # See BOOST_PACKAGE_NAME in cmake/boost.cmake
    # 8.0.35
    depends_on("boost@1.77.0 cxxstd=17", type="build", when="@8.0.35 cxxstd=17")

    # TODO: replace this with an explicit list of components of Boost,
    # for instance depends_on('boost +filesystem')
    # See https://github.com/spack/spack/pull/22303 for reference
    depends_on(Boost.with_default_variants, when="@:8.0.35")

    depends_on("openssl@3:")
    requires("cxxstd=17", when="@:8.0.35")

    depends_on("zstd")

    depends_on("patchelf", type="build")
    depends_on("curl")
    depends_on("curl libs=shared", when="@26.10: ~client_only platform=linux")
    depends_on("zlib-api")
    conflicts("^zlib@:1.2.12", when="@26.10:")
    depends_on("libevent", when="@:8.0.35")
    depends_on("lz4")

    depends_on("rpcsvc-proto")
    depends_on("ncurses")
    depends_on("libtirpc", when="platform=linux")
    # Oracle's default bundled FIDO2 build uses libudev on Linux.
    depends_on("systemd", when="@26.10: platform=linux")
    depends_on("libedit", type=("build", "run"))
    depends_on("bison@2.1:", type="build", when="@:8.0.35")
    depends_on("bison@3.0.4:", type="build", when="@26.10: ~client_only")
    depends_on("diffutils", type="build", when="platform=linux %gcc")
    depends_on("perl", type="build")
    depends_on("m4", type="build", when="@develop platform=solaris")

    @property
    def command(self):
        return Executable(self.prefix.bin.mysql_config)

    @property
    def libs(self):
        return find_libraries("libmysqlclient", root=self.prefix, recursive=True)

    def url_for_version(self, version):
        url = "https://dev.mysql.com/get/Downloads/MySQL-{0}/mysql-{1}.tar.gz"
        return url.format(version.up_to(2), version)

    @run_before("cmake")
    def perl_shebang(self):
        filter_file(
            r"^#!\s*/usr/bin/perl",
            "#!" + self.spec["perl"].command.path,
            join_path(self.stage.source_path, "scripts", "invoke-with-relative-paths.pl"),
        )

    def cmake_args(self):
        spec = self.spec
        args = [
            self.define("REPRODUCIBLE_BUILD", True),
            self.define("WITH_CURL", spec["curl"].prefix),
            self.define("WITH_EDITLINE", "system"),
            self.define("WITH_LZ4", "system"),
            self.define("WITH_SSL", spec["openssl"].prefix),
            self.define("WITH_ZLIB", "system"),
            self.define_from_variant("WITHOUT_SERVER", "client_only"),
            self.define("WITH_ZSTD", "system"),
        ]
        if spec.satisfies("@:8.0.35"):
            args.extend(
                [
                    self.define("WITH_LIBEVENT", "system"),
                    self.define("WITH_BOOST", spec["boost"].prefix),
                    self.define("LOCAL_BOOST_DIR", spec["boost"].prefix),
                ]
            )
        elif spec.satisfies("~client_only"):
            args.append(self.define("WITH_UNIT_TESTS", self.run_tests))
            if spec.satisfies("platform=linux"):
                # The custom-prefix lookup otherwise prefers libcurl.a without its dependencies.
                curl_libs = find_libraries("libcurl", root=spec["curl"].prefix, recursive=True)
                args.append(self.define("INTERNAL_CURL_LIBRARY", curl_libs[0]))
        return args

    @when("@:8.0.35")
    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        cxxstd = self.spec.variants["cxxstd"].value
        flag = getattr(self.compiler, "cxx{0}_flag".format(cxxstd))
        if flag:
            env.append_flags("CXXFLAGS", flag)
        if cxxstd != "98":
            if int(cxxstd) > 11:
                env.append_flags("CXXFLAGS", "-Wno-deprecated-declarations")
            if int(cxxstd) > 14:
                env.append_flags("CXXFLAGS", "-Wno-error=register")

    @run_before("install")
    def fixup_mysqlconfig(self):
        if self.spec.satisfies("platform=windows"):
            return

        compression_flags = {}
        if self.spec.satisfies("@26.10: platform=linux"):
            # The generated SDK flags name the compression libraries without their Spack paths.
            for flag, package in (("-lz", "zlib-api"), ("-lzstd", "zstd")):
                directories = self.spec[package].libs.directories
                paths = [f"-L{directory} -Wl,-R,{directory}" for directory in directories]
                compression_flags[flag] = " ".join([*paths, flag])

        with working_dir(self.build_directory):
            for config in ("scripts/mysql_config", "scripts/mysqlclient.pc"):
                if os.path.exists(config):
                    filter_file(" -lzlib ", " -lz ", config)
                    for flag, replacement in compression_flags.items():
                        filter_file(rf"(?<!\S){flag}(?!\S)", replacement, config)
