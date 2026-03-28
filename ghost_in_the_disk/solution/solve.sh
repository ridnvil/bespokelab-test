#!/bin/bash
set -e

echo "Searching for processes holding deleted files..."
# 1. Cari semua PID yang memegang file bertanda (deleted)
# lsof +L1 mencari link count < 1
PIDS=$(lsof +L1 | grep 'heavy_audit.log' | awk '{print $2}' | sort -u)

if [ -z "$PIDS" ]; then
    echo "No ghost processes found. Checking /proc..."
    # Fallback: cari manual di /proc jika lsof gagal
    PIDS=$(ls -l /proc/*/fd/* 2>/dev/null | grep 'deleted' | cut -d'/' -f3 | sort -u)
fi

if [ ! -z "$PIDS" ]; then
    echo "Killing processes: $PIDS"
    kill -9 $PIDS
else
    echo "Nothing found to kill."
fi

# 2. Verifikasi disk space
sleep 2
df -h /