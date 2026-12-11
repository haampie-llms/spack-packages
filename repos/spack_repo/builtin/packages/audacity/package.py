# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage, generator

from spack.package import *


class Audacity(CMakePackage):
    """Audacity is a cross-platform multitrack audio editor. It allows
    you to record sounds directly or to import files in various formats.
    It features a few simple effects, all of the editing features you
    should need, and unlimited undo. The GUI was built with wxWidgets
    and the audio I/O supports PulseAudio, OSS and ALSA under Linux."""

    homepage = "https://audacity.sourceforge.net"
    url = "https://github.com/audacity/audacity/archive/Audacity-2.4.2.tar.gz"

    license("GPL-3.0-or-later")

    version(
        "4.0.2",
        sha256="4799c2ce2deabacf2be8d6d6b3c5a5621bcd3aacf7c1c38bd0a3f2598f1034c0",
        url="https://github.com/audacity/audacity/releases/download/"
        "Audacity-4.0.2/audacity-sources-4.0.2.tar.xz",
    )
    version("2.4.2", sha256="cdb4800c8e9d1d4ca19964caf8d24000f80286ebd8a4db566c2622449744c099")
    version("2.4.1", sha256="50240f07471373a7e5c2df65cc26eeeaaced9a0850ad1f95cb795f171ea3009f")
    version("2.4.0", sha256="5d1c096d7b04ff8d5dbca3dca5b9d9f8e62093b5ea6e57ae5f821ae3132dc88f")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("wxwidgets", when="@:3")

    with when("@4:"):
        generator("ninja")
        depends_on("cmake@3.25:", type="build")
        depends_on("git", type="build")
        depends_on("gmake", type="build")
        depends_on("ninja", type="build")
        depends_on("patchelf", type="build", when="platform=linux")
        depends_on("pkgconfig", type="build")
        depends_on("qt-base@6.10:+gui+network+opengl+widgets")
        depends_on("qt-base+dbus", when="platform=linux")
        depends_on("qt-declarative@6.10:")
        depends_on("qt-5compat@6.10:+qml")
        depends_on("qt-networkauth@6.10:")
        depends_on("qt-shadertools@6.10:")
        depends_on("qt-svg@6.10:+widgets")
        depends_on("qt-tools@6.10:+linguist")

        depends_on("alsa-lib", when="platform=linux")
        depends_on("jack2", when="platform=linux")
        depends_on("libiconv", when="platform=linux")
        depends_on("systemd", when="platform=linux")
        depends_on("ffmpeg@3:9+shared", type="run")
        depends_on("expat")
        depends_on("libogg")
        depends_on("libvorbis")
        depends_on("flac")
        depends_on("opus")
        depends_on("lame")
        depends_on("mpg123")
        depends_on("wavpack")
        depends_on("zlib-api")
        depends_on("libpng")
        depends_on("freetype")
        depends_on("harfbuzz")
        depends_on("rapidjson")
        depends_on("utf8cpp")

    patch("muse-extdeps-system-prefixes.patch", when="@=4.0.2")
    patch("muse-extdeps-linux-layout.patch", when="@=4.0.2 platform=linux")
    patch("muse-extdeps-wx-pcre-header.patch", when="@=4.0.2 platform=linux")
    patch("muse-extensions-qml-unity.patch", when="@=4.0.2 platform=linux")

    @when("@4:")
    def patch(self):
        # CMake invokes these dependency builds during its configure phase.
        filter_file(
            "--target install --parallel)",
            '--target install --parallel "${EXTDEPS_BUILD_JOBS}")',
            "muse_deps/buildtools/build_dependency.cmake",
            string=True,
        )

    @when("@4:")
    def cmake_args(self):
        args = [
            self.define("AU4_BUILD_CONFIGURATION", "app"),
            self.define("AU4_BUILD_MODE", "release"),
            self.define("MUSE_ENABLE_UNIT_TESTS", False),
            self.define("MUSE_COMPILE_USE_CCACHE", False),
            self.define("EXTDEPS_CACHE", join_path(self.stage.source_path, "offline-deps")),
            self.define("EXTDEPS_OVERRIDE_ALL", "REBUILD"),
            self.define("EXTDEPS_BUILD_JOBS", make_jobs),
        ]
        for library in (
            "expat",
            "ogg",
            "vorbis",
            "flac",
            "opus",
            "lame",
            "mpg123",
            "wavpack",
            "zlib",
            "libpng",
            "freetype",
            "harfbuzz",
            "rapidjson",
            "utfcpp",
        ):
            args.append(self.define("EXTDEPS_OVERRIDE_" + library.upper(), "SYSTEM"))
        for name, dependency in (
            ("OGG", "libogg"),
            ("VORBIS", "libvorbis"),
            ("FLAC", "flac"),
            ("OPUS", "opus"),
            ("ZLIB", "zlib-api"),
        ):
            args.append(self.define("EXTDEPS_SYSTEM_PREFIX_" + name, self.spec[dependency].prefix))
        if self.spec.satisfies("platform=linux"):
            args.extend(
                [
                    self.define("EXTDEPS_SYSTEM_PREFIX_JACK2", self.spec["jack2"].prefix),
                    self.define("EXTDEPS_SYSTEM_PREFIX_ALSA", self.spec["alsa-lib"].prefix),
                    self.define("EXTDEPS_SYSTEM_PREFIX_ICONV", self.spec["libiconv"].prefix),
                ]
            )
            if "gcc-runtime" in self.spec:
                args.append(
                    self.define("EXTDEPS_TOOLCHAIN_PREFIX", self.spec["gcc-runtime"].prefix)
                )
        return args

    @when("@4:")
    def setup_run_environment(self, env):
        env.prepend_path("LD_LIBRARY_PATH", self.spec["ffmpeg"].prefix.lib)
        # QtBase's default QML directory does not include split Qt modules.
        for dependency in ("qt-declarative", "qt-5compat"):
            env.prepend_path("QML_IMPORT_PATH", self.spec[dependency].prefix.qml)
