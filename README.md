# snappy 1.1.10 (Major v1)

VFX Platform 2025 compatible build package for snappy.

## Package Information

- **Package Name**: snappy
- **Version**: 1.1.10
- **Major Version**: 1
- **Repository**: vfxplatform-2025/snappy-1
- **Description**: A fast compressor/decompressor by Google

## Build Instructions

```bash
rez-build -i
```

## Package Structure

```
snappy/
├── 1.1.10/
│   ├── package.py      # Rez package configuration
│   ├── rezbuild.py     # Build script
│   ├── get_source.sh   # Source download script (if applicable)
│   └── README.md       # This file
```

## Installation

When built with `install` target, installs to: `/core/Linux/APPZ/packages/snappy/1.1.10`

## Version Strategy

This repository contains **Major Version 1** of snappy. Different major versions are maintained in separate repositories:

- Major v1: `vfxplatform-2025/snappy-1`

## VFX Platform 2025

This package is part of the VFX Platform 2025 initiative, ensuring compatibility across the VFX industry standard software stack.
