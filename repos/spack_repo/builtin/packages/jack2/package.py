# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.waf import WafPackage

from spack.package import *


class Jack2(WafPackage):
    """JACK Audio Connection Kit version 2 client and server."""

    homepage = "https://jackaudio.org/"
    url = "https://github.com/jackaudio/jack2/archive/refs/tags/v1.9.22.tar.gz"
    license("GPL-2.0-or-later AND LGPL-2.1-or-later")

    version("1.9.22", sha256="1e42b9fc4ad7db7befd414d45ab2f8a159c0b30fcd6eee452be662298766a849")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("python@:3.11", type="build")
    requires("platform=linux")
    depends_on("alsa-lib@1.0.18:")

    def configure_args(self):
        return [
            "--libdir=" + self.prefix.lib,
            "--autostart=none",
            "--alsa=yes",
            "--firewire=no",
            "--iio=no",
            "--portaudio=no",
            "--winmme=no",
            "--celt=no",
            "--opus=no",
            "--samplerate=no",
            "--systemd=no",
            "--db=no",
            "--tests=no",
            "--doxygen=no",
        ]
