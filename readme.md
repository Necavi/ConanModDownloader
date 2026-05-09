# ConanModDownloader

## Overview

This set of scripts will automatically download and update a Linux Conan server's mods.

## Installation

Copy all script files into the root of the Conan Server folder.

Add mod ids to the "ServerModList" key in ConanSandbox/Saved/Config/LinuxServer/ServerSettings.ini.

## Use

Run the server using start.sh. This script will automatically install/update Conan then install/update all of the listed mods before finally running the server.

## Notes

Currently there is no batching or other optimizations performed. Large numbers of mods may make server booting take longer.

This is also very much a thrown-together, early draft. Improvements and optimizations will come over time.