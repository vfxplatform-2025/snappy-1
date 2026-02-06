#!/bin/bash
set -e

VERSION=1.1.10
SRC_DIR="source/snappy-${VERSION}"
TAR_NAME="snappy-${VERSION}.tar.gz"
URL="https://github.com/google/snappy/archive/refs/tags/${VERSION}.tar.gz"

mkdir -p source
cd source

if [ ! -f "$TAR_NAME" ]; then
    echo "⬇️ Downloading snappy ${VERSION}"
    curl -L -o "$TAR_NAME" "$URL"
fi

if [ ! -d "snappy-${VERSION}" ]; then
    echo "📦 Extracting..."
    tar -xzf "$TAR_NAME"
fi

echo "✅ Snappy source ready at ${SRC_DIR}"

