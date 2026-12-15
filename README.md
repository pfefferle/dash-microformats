# dash-microformats

dash-microformats is a docset for [Dash](https://kapeli.com/dash) with the [profiles](https://microformats.org/wiki/profile-uris) of the classic microformats, like hCard or hCalendar, and [XFN](https://gmpg.org/xfn/).

The search finds the formats and their properties. For the newer version see [dash-microformats2](https://github.com/pfefferle/dash-microformats2).

![](screenshot.png)

## Installing

Open the preferences of Dash, switch to `Downloads`, click `+` and enter the feed URL
`https://raw.githubusercontent.com/pfefferle/dash-microformats/master/microformats.xml`.

## Build

The build needs Python 3 with the packages from `requirements.txt` (`$ pip install -r requirements.txt`).

`$ ./build.py` downloads the profiles to `cache`, generates `Microformats.docset` and packs `microformats.tgz`. With `--cached` it uses the profiles of the last download.

New profiles are added automatically, if they are linked in the [wiki](https://microformats.org/wiki/profile-uris).

## Release

Run the "Release docset" workflow on the `master` branch and enter the new version. It builds the docset from the latest profiles, creates the GitHub release and updates `microformats.xml`, so that Dash offers the update. On any other branch, the workflow only builds the docset and attaches it to the run.

## Licenses

The profiles are published under the licenses of their authors, see the individual documents.
