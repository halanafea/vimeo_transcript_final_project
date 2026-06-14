"""Setup for vimeo_transcript XBlock."""


import os

from setuptools import setup


def package_data(pkg, roots):
    """Generic function to find package_data.

    All of the files under each of the `roots` will be declared as package
    data for package `pkg`.

    """
    data = []
    for root in roots:
        for dirname, _, files in os.walk(os.path.join(pkg, root)):
            for fname in files:
                data.append(os.path.relpath(os.path.join(dirname, fname), pkg))

    return {pkg: data}


setup(
    name='vimeo_transcript-xblock',
    version='0.1',
    description='vimeo_transcript XBlock',   # TODO: write a better description.
    license='UNKNOWN',          # TODO: choose a license: 'AGPL v3' and 'Apache 2.0' are popular.
    packages=[
        'vimeo_transcript',
    ],
    install_requires=[
        'XBlock',
        'requests',
    ],
    entry_points={
        'xblock.v1': [
            'vimeo_transcript = vimeo_transcript.vimeo_transcript:VimeoTranscriptXBlock',
        ]
    },
    package_data=package_data("vimeo_transcript", ["static", "public"]),
)
