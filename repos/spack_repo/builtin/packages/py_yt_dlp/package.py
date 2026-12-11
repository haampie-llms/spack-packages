# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyYtDlp(PythonPackage):
    """A feature-rich command-line audio/video downloader."""

    homepage = "https://github.com/yt-dlp/yt-dlp"
    pypi = "yt_dlp/yt_dlp-2025.11.12.tar.gz"

    license("Unlicense")

    version("2026.12.6", sha256="3001cfa50c0f272c708a4c4b309fbfd0548334ae85b09d5488e338d878c62a75")
    version(
        "2026.11.23", sha256="1db83772a8de7855a2dab551a94d7f617c88629dfdf506531c06b369b47f88a4"
    )
    version(
        "2025.11.12", sha256="5f0795a6b8fc57a5c23332d67d6c6acf819a0b46b91a6324bae29414fa97f052"
    )

    variant("default", default=True, description="Install networking dependencies")

    depends_on("py-hatchling@1.27:", type="build")
    depends_on("python@3.11:", when="@2026.11.23:", type=("build", "run"))

    with default_args(type=("build", "run")):
        with when("+default"):
            depends_on("py-brotli")
            depends_on("py-certifi")
            depends_on("py-certifi@2026.10.19:", when="@2026.11.23:")
            depends_on("py-mutagen")
            depends_on("py-pycryptodomex")
            depends_on("py-requests@2.32.2:2")
            depends_on("py-urllib3@2.0.2:2")
            depends_on("py-websockets@13:")
            depends_on("py-yt-dlp-ejs@0.3.1", when="@:2025.11.12")
            depends_on("py-yt-dlp-ejs@=0.8.0", when="@=2026.11.23")
            depends_on("py-yt-dlp-ejs@=0.9.0", when="@=2026.12.6")
